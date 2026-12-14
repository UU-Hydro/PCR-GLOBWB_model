import calendar
import datetime
import logging
import math
import os

import numpy as np
import pcraster as pcr

from pcrglobwb.common import virtualOS as vos
from pcrglobwb.evaporation import hamonETPFunctions as hamon_et0
from pcrglobwb.evaporation import ref_pot_et_penman_monteith as penman_monteith
from pcrglobwb.evaporation import shortwave_radiation as sw_rad
from pcrglobwb.ncConverter import PCR2netCDF

logger = logging.getLogger(__name__)


def monthly_file_name(template, year, month):
    # positional fields cannot say which one is the year, so the order is taken from the file that exists
    n_fields = template.count("%") - 2 * template.count("%%")
    if n_fields == 2:
        orders = [(year, month), (month, year)]
    elif n_fields == 4:
        orders = [(year, month, month, year), (month, year, year, month)]
    else:
        raise ValueError(
            f"{template}: a monthly file name needs 2 or 4 fields (year and month), found {n_fields}"
        )
    candidates = list(dict.fromkeys(template % order for order in orders))
    existing = [name for name in candidates if os.path.exists(name)]
    if not existing:
        raise FileNotFoundError(
            f"no monthly file for {year}-{month:02d}; tried: {', '.join(candidates)}"
        )
    if len(existing) > 1:
        raise ValueError(
            f"ambiguous monthly file for {year}-{month:02d}: {', '.join(existing)}"
        )
    return existing[0]


class Meteo:

    def getState(self):

        result = {}

        # annual average precipitation over the last 365 days (m/day)
        result["avgAnnualPrecipitation"] = self.avgAnnualPrecipitation

        # annual average temperature and diurnal temperature difference over the last 365 days (degC)
        result["avgAnnualTemperature"] = self.avgAnnualTemperature
        result["avgAnnualDiurnalDeltaTemp"] = self.avgAnnualDiurnalDeltaTemp

        return result

    def getPseudoState(self):
        result = {}

        return result

    def getICs(self, iniItems, iniConditions=None):

        self.initialize_states(iniItems, iniConditions)

    def initialize_states(self, iniItems, iniConditions):

        # initial conditions (m) at the start of the model (read from file)
        if iniConditions is None:

            if "avgAnnualPrecipitationIni" in iniItems.meteoOptions:
                self.avgAnnualPrecipitation = vos.readPCRmapClone(
                    iniItems.meteoOptions["avgAnnualPrecipitationIni"],
                    self.tmpDir,
                    self.inputDir,
                )
            else:
                self.avgAnnualPrecipitation = pcr.scalar(0.0)

            if "avgAnnualTemperatureIni" in iniItems.meteoOptions:
                self.avgAnnualTemperature = vos.readPCRmapClone(
                    iniItems.meteoOptions["avgAnnualTemperatureIni"],
                    self.tmpDir,
                    self.inputDir,
                )
            else:
                self.avgAnnualTemperature = pcr.scalar(0.0)

            if "avgAnnualDiurnalDeltaTempIni" in iniItems.meteoOptions:
                self.avgAnnualDiurnalDeltaTemp = vos.readPCRmapClone(
                    iniItems.meteoOptions["avgAnnualDiurnalDeltaTempIni"],
                    self.tmpDir,
                    self.inputDir,
                )
            else:
                self.avgAnnualDiurnalDeltaTemp = pcr.scalar(0.0)

        # during/after spin-up
        else:

            self.avgAnnualPrecipitation = iniConditions["meteo"][
                "avgAnnualPrecipitation"
            ]
            self.avgAnnualTemperature = iniConditions["meteo"]["avgAnnualTemperature"]
            self.avgAnnualDiurnalDeltaTemp = iniConditions["meteo"][
                "avgAnnualDiurnalDeltaTemp"
            ]

        # these values cannot be negative
        self.avgAnnualPrecipitation = pcr.ifthen(
            self.landmask, pcr.max(0.0, pcr.cover(self.avgAnnualPrecipitation, 0.0))
        )
        self.avgAnnualDiurnalDeltaTemp = pcr.ifthen(
            self.landmask, pcr.max(0.0, pcr.cover(self.avgAnnualDiurnalDeltaTemp, 0.0))
        )

        # these values can be negative
        self.avgAnnualTemperature = pcr.ifthen(self.landmask, self.avgAnnualTemperature)

    def __init__(self, iniItems, landmask, spinUp):

        self.tmpDir = iniItems.tmpDir
        self.inputDir = iniItems.globalOptions["inputDir"]

        self.landmask = landmask
        if iniItems.globalOptions["landmask"] != "None":
            self.landmask = vos.readPCRmapClone(
                iniItems.globalOptions["landmask"],
                self.tmpDir,
                self.inputDir,
            )
        # note: to keep the water balance consistent during downscaling, perhaps we should not mask during the calculation (only for reporting and reading initial conditions)

        # option to ignore snow (temperature is set to 25 degC)
        self.ignore_snow = False
        if (
            "ignoreSnow" in iniItems.meteoOptions
            and iniItems.meteoOptions["ignoreSnow"] == "True"
        ):
            self.ignore_snow = True

        # only netCDF input files are supported (since 19 Feb 2014)
        self.preFileNC = vos.getFullPath(
            iniItems.meteoOptions["precipitationNC"], self.inputDir
        )
        self.tmpFileNC = vos.getFullPath(
            iniItems.meteoOptions["temperatureNC"], self.inputDir
        )

        self.refETPotMethod = iniItems.meteoOptions["referenceETPotMethod"]
        logger.info(f"Reference potential evaporation method: {self.refETPotMethod}")

        # Penman-Monteith class
        if self.refETPotMethod == "Penman-Monteith":
            self.penman_monteith = penman_monteith.penmanMonteithET(windHeight=10.00)
            logger.info("Penman-Monteith instantiated for wind data at 10 m height")
            # TODO: make windHeight flexible

        if self.refETPotMethod == "Input":
            self.etpFileNC = vos.getFullPath(
                iniItems.meteoOptions["refETPotFileNC"], self.inputDir
            )

        # extra meteo variables needed for the Penman-Monteith method
        self.extra_meteo_var_names = [
            "wind_speed_10m",
            "wind_speed_10m_u_comp",
            "wind_speed_10m_v_comp",
            "atmospheric_pressure",
            "extraterestrial_radiation",
            "down_shortwave_radiation",
            "net_longwave_radiation",
            "relative_humidity",
            "net_shortwave_radiation",
            "albedo",
            "air_temperature_max",
            "air_temperature_min",
            "dewpoint_temperature_avg",
            "vapour_pressure",
        ]

        # RvB (13 Jul 2016): conversion constants and factors and variable names for easier use of netCDF
        # climate input files; modified by EHS (20 Aug 2016)
        self.preConst = 0.0
        self.preFactor = 1.0
        self.tmpConst = 0.0
        self.tmpFactor = 1.0
        self.refETPotConst = 0.0
        self.refETPotFactor = 1.0
        self.read_meteo_conversion_factors(iniItems.meteoOptions)
        self.preVarName = "precipitation"
        self.tmpVarName = "temperature"
        self.refETPotVarName = "evapotranspiration"
        self.read_meteo_variable_names(iniItems.meteoOptions)

        # latitudes, required to calculate referenceETPot with the Hamon and Penman-Monteith methods
        self.latitudes = pcr.ycoordinate(pcr.boolean(1.0))
        self.latitudes_in_radian = vos.deg2rad(self.latitudes)

        self.lon = pcr.pcr2numpy(pcr.xcoordinate(pcr.boolean(1.0)), np.nan)[0, :]
        self.lat = pcr.pcr2numpy(pcr.ycoordinate(pcr.boolean(1.0)), np.nan)[0, :]

        # shortwave radiation class, required for the Bristow-Campbell method
        self.sw_rad_based_on_bristow_campbell = False
        if ("down_shortwave_radiation" in iniItems.meteoOptions) and (
            iniItems.meteoOptions["down_shortwave_radiation"] == "Bristow-Campbell"
        ):

            self.sw_rad_based_on_bristow_campbell = True

            logger.info("Shortwave radiation: Bristow-Campbell (Winslow et al., 2001)")

            self.elevation_meteo = pcr.cover(
                vos.readPCRmapClone(
                    iniItems.meteoOptions["dem_for_input_meteo"],
                    self.tmpDir,
                    self.inputDir,
                ),
                0.0,
            )

        # daily time step
        self.usingDailyTimeStepForcingData = False
        if iniItems.timeStep == 1.0 and iniItems.timeStepUnit == "day":
            self.usingDailyTimeStepForcingData = True

        # option to remove drizzle: precipitation below 0.00001 m/day (0.01 kg.m-2.day-1) is ignored
        self.rounddownPrecipitation = False

        self.forcingDownscalingOptions(iniItems)

        # option to use one netCDF file per year
        self.precipitation_set_per_year = (
            iniItems.meteoOptions["precipitation_set_per_year"] == "True"
        )
        self.temperature_set_per_year = (
            iniItems.meteoOptions["temperature_set_per_year"] == "True"
        )
        self.refETPotFileNC_set_per_year = (
            iniItems.meteoOptions["refETPotFileNC_set_per_year"] == "True"
        )

        # option to downscale meteo with a daily climatological factor
        self.using_daily_factor_for_downscaling = False
        if (
            "using_daily_factor_for_downscaling" in iniItems.meteoDownscalingOptions
            and iniItems.meteoDownscalingOptions["using_daily_factor_for_downscaling"]
            == "True"
        ):
            self.using_daily_factor_for_downscaling = True
            self.precip_downscaling_factor_file = vos.getFullPath(
                iniItems.meteoDownscalingOptions["precip_downscaling_factor_file"],
                self.inputDir,
            )
            self.precip_drydays_file = vos.getFullPath(
                iniItems.meteoDownscalingOptions["precip_drydays_file"], self.inputDir
            )
            self.temp_downscaling_factor_file = vos.getFullPath(
                iniItems.meteoDownscalingOptions["temp_downscaling_factor_file"],
                self.inputDir,
            )
            self.evap_downscaling_factor_file = vos.getFullPath(
                iniItems.meteoDownscalingOptions["evap_downscaling_factor_file"],
                self.inputDir,
            )

            # TODO: expand this for T and ET0
        self.iniItems = iniItems

        self.getICs(iniItems, spinUp)

        options = iniItems.meteoOptions
        self.report = all(
            option in options
            for option in (
                "outDailyTotNC",
                "outMonthTotNC",
                "outMonthAvgNC",
                "outMonthEndNC",
                "outAnnuaTotNC",
                "outAnnuaAvgNC",
                "outAnnuaEndNC",
            )
        )
        if self.report:
            self.outDailyTotNC = options["outDailyTotNC"].split(",")
            self.outMonthTotNC = options["outMonthTotNC"].split(",")
            self.outMonthAvgNC = options["outMonthAvgNC"].split(",")
            self.outMonthEndNC = options["outMonthEndNC"].split(",")
            self.outAnnuaTotNC = options["outAnnuaTotNC"].split(",")
            self.outAnnuaAvgNC = options["outAnnuaAvgNC"].split(",")
            self.outAnnuaEndNC = options["outAnnuaEndNC"].split(",")
            # daily netCDF output
            self.outNCDir = iniItems.outNCDir
            self.netcdfObj = PCR2netCDF(iniItems)
            if self.outDailyTotNC[0] != "None":
                for var in self.outDailyTotNC:
                    self.netcdfObj.createNetCDF(
                        f"{self.outNCDir}/{var}_dailyTot.nc",
                        var,
                        "undefined",
                    )
            # monthly netCDF output: totals
            if self.outMonthTotNC[0] != "None":
                for var in self.outMonthTotNC:
                    # accumulator
                    vars(self)[f"{var}MonthTot"] = None
                    self.netcdfObj.createNetCDF(
                        f"{self.outNCDir}/{var}_monthTot.nc",
                        var,
                        "undefined",
                    )
            # averages
            if self.outMonthAvgNC[0] != "None":
                for var in self.outMonthAvgNC:
                    # accumulator
                    vars(self)[f"{var}MonthTot"] = None
                    vars(self)[f"{var}MonthAvg"] = None
                    self.netcdfObj.createNetCDF(
                        f"{self.outNCDir}/{var}_monthAvg.nc",
                        var,
                        "undefined",
                    )
            # end of month
            if self.outMonthEndNC[0] != "None":
                for var in self.outMonthEndNC:
                    self.netcdfObj.createNetCDF(
                        f"{self.outNCDir}/{var}_monthEnd.nc",
                        var,
                        "undefined",
                    )
            # yearly netCDF output: totals
            if self.outAnnuaTotNC[0] != "None":
                for var in self.outAnnuaTotNC:
                    # accumulator
                    vars(self)[f"{var}AnnuaTot"] = None
                    self.netcdfObj.createNetCDF(
                        f"{self.outNCDir}/{var}_annuaTot.nc",
                        var,
                        "undefined",
                    )
            # averages
            if self.outAnnuaAvgNC[0] != "None":
                for var in self.outAnnuaAvgNC:
                    vars(self)[f"{var}AnnuaAvg"] = None
                    # accumulator
                    vars(self)[f"{var}AnnuaTot"] = None
                    self.netcdfObj.createNetCDF(
                        f"{self.outNCDir}/{var}_annuaAvg.nc",
                        var,
                        "undefined",
                    )
            # end of year
            if self.outAnnuaEndNC[0] != "None":
                for var in self.outAnnuaEndNC:
                    self.netcdfObj.createNetCDF(
                        f"{self.outNCDir}/{var}_annuaEnd.nc",
                        var,
                        "undefined",
                    )

    def read_meteo_conversion_factors(self, meteoOptions):

        # conversion constants and factors for precipitation, temperature and reference potential evaporation
        if "precipitationConstant" in meteoOptions:
            self.preConst = pcr.cover(
                vos.readPCRmapClone(
                    meteoOptions["precipitationConstant"],
                    self.tmpDir,
                    self.inputDir,
                ),
                0.0,
            )
        if "precipitationFactor" in meteoOptions:
            self.preFactor = pcr.cover(
                vos.readPCRmapClone(
                    meteoOptions["precipitationFactor"],
                    self.tmpDir,
                    self.inputDir,
                ),
                1.0,
            )
        if "temperatureConstant" in meteoOptions:
            self.tmpConst = pcr.cover(
                vos.readPCRmapClone(
                    meteoOptions["temperatureConstant"],
                    self.tmpDir,
                    self.inputDir,
                ),
                0.0,
            )
        if "temperatureFactor" in meteoOptions:
            self.tmpFactor = pcr.cover(
                vos.readPCRmapClone(
                    meteoOptions["temperatureFactor"],
                    self.tmpDir,
                    self.inputDir,
                ),
                1.0,
            )
        if "referenceEPotConstant" in meteoOptions:
            self.refETPotConst = pcr.cover(
                vos.readPCRmapClone(
                    meteoOptions["referenceEPotConstant"],
                    self.tmpDir,
                    self.inputDir,
                ),
                0.0,
            )
        if "referenceEPotFactor" in meteoOptions:
            self.refETPotFactor = pcr.cover(
                vos.readPCRmapClone(
                    meteoOptions["referenceEPotFactor"],
                    self.tmpDir,
                    self.inputDir,
                ),
                1.0,
            )

        # conversion constants and factors for the extra meteo variables
        for meteo_var_name in self.extra_meteo_var_names:
            consta_var_name = f"consta_for_{meteo_var_name}"
            vars(self)[consta_var_name] = pcr.spatial(pcr.scalar(0.0))
            if consta_var_name in meteoOptions:
                vars(self)[consta_var_name] = pcr.cover(
                    vos.readPCRmapClone(
                        meteoOptions[consta_var_name],
                        self.tmpDir,
                        self.inputDir,
                    ),
                    0.0,
                )
            factor_var_name = f"factor_for_{meteo_var_name}"
            vars(self)[factor_var_name] = pcr.spatial(pcr.scalar(1.0))
            if factor_var_name in meteoOptions:
                vars(self)[factor_var_name] = pcr.cover(
                    vos.readPCRmapClone(
                        meteoOptions[factor_var_name],
                        self.tmpDir,
                        self.inputDir,
                    ),
                    1.0,
                )

    def read_meteo_variable_names(self, meteoOptions):

        if "precipitationVariableName" in meteoOptions:
            self.preVarName = meteoOptions["precipitationVariableName"]
        if "temperatureVariableName" in meteoOptions:
            self.tmpVarName = meteoOptions["temperatureVariableName"]
        if "referenceEPotVariableName" in meteoOptions:
            self.refETPotVarName = meteoOptions["referenceEPotVariableName"]

    def forcingDownscalingOptions(self, iniItems):

        self.downscalePrecipitationOption = False
        self.downscaleTemperatureOption = False
        self.downscaleReferenceETPotOption = False

        if "meteoDownscalingOptions" in iniItems.allSections:

            if iniItems.meteoDownscalingOptions["downscalePrecipitation"] == "True":
                self.downscalePrecipitationOption = True
                logger.info(
                    "Precipitation forcing will be downscaled to the cloneMap resolution."
                )

            if iniItems.meteoDownscalingOptions["downscaleTemperature"] == "True":
                self.downscaleTemperatureOption = True
                logger.info(
                    "Temperature forcing will be downscaled to the cloneMap resolution."
                )

            if iniItems.meteoDownscalingOptions["downscaleReferenceETPot"] == "True":
                self.downscaleReferenceETPotOption = True
                logger.info("Downscaling reference potential evaporation to cloneMap")

                # with the Hamon method, referencePotET is calculated from temperature, so it may not need downscaling
                # (particularly if temperature is already given at high resolution)

        if (
            self.downscalePrecipitationOption
            or self.downscaleTemperatureOption
            or self.downscaleReferenceETPotOption
        ):

            # anomaly DEM
            highResolutionDEM = vos.readPCRmapClone(
                iniItems.meteoDownscalingOptions["highResolutionDEM"],
                self.tmpDir,
                self.inputDir,
            )
            highResolutionDEM = pcr.cover(highResolutionDEM, 0.0)
            highResolutionDEM = pcr.max(highResolutionDEM, 0.0)
            self.meteoDownscaleIds = vos.readPCRmapClone(
                iniItems.meteoDownscalingOptions["meteoDownscaleIds"],
                self.tmpDir,
                self.inputDir,
                isLddMap=False,
                cover=None,
                isNomMap=True,
            )
            self.cellArea = vos.readPCRmapClone(
                iniItems.routingOptions["cellAreaMap"],
                self.tmpDir,
                self.inputDir,
            )
            loweResolutionDEM = pcr.areatotal(
                pcr.cover(highResolutionDEM * self.cellArea, 0.0),
                self.meteoDownscaleIds,
            ) / pcr.areatotal(pcr.cover(self.cellArea, 0.0), self.meteoDownscaleIds)
            # (m)
            self.anomalyDEM = highResolutionDEM - loweResolutionDEM

            # temperature lapse rate (netCDF) file
            self.temperLapseRateNC = vos.getFullPath(
                iniItems.meteoDownscalingOptions["temperLapseRateNC"], self.inputDir
            )
            # TODO: remove this criterion
            self.temperatCorrelNC = vos.getFullPath(
                iniItems.meteoDownscalingOptions["temperatCorrelNC"], self.inputDir
            )

            # precipitation lapse rate (netCDF) file
            self.precipLapseRateNC = vos.getFullPath(
                iniItems.meteoDownscalingOptions["precipLapseRateNC"], self.inputDir
            )
            # TODO: remove this criterion
            self.precipitCorrelNC = vos.getFullPath(
                iniItems.meteoDownscalingOptions["precipitCorrelNC"], self.inputDir
            )

        else:
            logger.info("No forcing downscaling is implemented.")

        # forcing smoothing options (experimental; must be tested)
        self.forcingSmoothing = False
        if (
            "meteoDownscalingOptions" in iniItems.allSections
            and "smoothingWindowsLength" in iniItems.meteoDownscalingOptions
        ):

            if float(iniItems.meteoDownscalingOptions["smoothingWindowsLength"]) > 0.0:
                self.forcingSmoothing = True
                self.smoothingWindowsLength = vos.readPCRmapClone(
                    iniItems.meteoDownscalingOptions["smoothingWindowsLength"],
                    self.tmpDir,
                    self.inputDir,
                )
                logger.info(
                    "Forcing data will be smoothed with 'windowaverage' using the window length:"
                    + str(iniItems.meteoDownscalingOptions["smoothingWindowsLength"])
                )

    def update(self, routing, currTimeStep):
        self.read_forcings(currTimeStep)

        self.precipitation_before_downscaling = pcr.ifthen(
            self.landmask, self.precipitation
        )
        if self.downscalePrecipitationOption:
            self.downscalePrecipitation(
                currTimeStep,
                read_factor_from_file=self.using_daily_factor_for_downscaling,
            )

        # downscale the average temperature
        self.temperature_before_downscaling = pcr.ifthen(
            self.landmask, self.temperature
        )
        if self.downscaleTemperatureOption:
            self.downscaleTemperature(
                currTimeStep,
                read_factor_from_file=self.using_daily_factor_for_downscaling,
            )

        # downscale the minimum temperature
        if self.air_temperature_min is not None and self.downscaleTemperatureOption:
            self.air_temperature_min = self.downscaleTemperatureFunction(
                currTimeStep, self.air_temperature_min
            )
            self.air_temperature_min = pcr.min(
                self.temperature, self.air_temperature_min
            )

        # downscale the maximum temperature
        if self.air_temperature_max is not None and self.downscaleTemperatureOption:
            self.air_temperature_max = self.downscaleTemperatureFunction(
                currTimeStep, self.air_temperature_max
            )
            self.air_temperature_max = pcr.max(
                self.temperature, self.air_temperature_max
            )

        # convert the radiation inputs to W.m-2; only variables given as input files (the default
        # input unit is J.m-2.day-1); the estimates below are calculated in W.m-2

        # extraterrestrial radiation
        if self.extraterestrial_radiation is not None:
            logger.info("Extraterestrial radiation is obtained from the input file.")
            if (
                self.iniItems.meteoOptions.get(
                    "extraterestrial_radiation_input_in_w_per_m2"
                )
                != "True"
            ):
                self.extraterestrial_radiation = (
                    self.extraterestrial_radiation / 1e6 / 0.0864
                )
            self.extraterestrial_radiation = pcr.max(
                0.0, self.extraterestrial_radiation
            )

        # down_shortwave_radiation: incoming (downward) shortwave radiation at the surface, e.g. ERA5 ssrd or W5E5 rsds
        if self.down_shortwave_radiation is not None:
            logger.info("Shortwave (solar) radiation is obtained from the input file.")
            if (
                self.iniItems.meteoOptions.get(
                    "down_shortwave_radiation_input_in_w_per_m2"
                )
                != "True"
            ):
                self.down_shortwave_radiation = (
                    self.down_shortwave_radiation / 1e6 / 0.0864
                )
            self.down_shortwave_radiation = pcr.max(0.0, self.down_shortwave_radiation)

        # net_shortwave_radiation: net shortwave radiation of the actual surface (downward positive), e.g. ERA5 ssr;
        # in the unit of the downward shortwave radiation
        if self.net_shortwave_radiation is not None:
            if (
                self.iniItems.meteoOptions.get(
                    "down_shortwave_radiation_input_in_w_per_m2"
                )
                != "True"
            ):
                self.net_shortwave_radiation = (
                    self.net_shortwave_radiation / 1e6 / 0.0864
                )
            self.net_shortwave_radiation = pcr.max(0.0, self.net_shortwave_radiation)

        # net_longwave_radiation: net OUTGOING longwave radiation (upward positive, FAO-56 Rnl), i.e. emitted minus
        # downward longwave; ERA5 str (surface net thermal radiation) is downward positive and needs
        # factor_for_net_longwave_radiation = -1; downward longwave alone (ERA5 strd, W5E5 rlds) cannot be used
        if self.net_longwave_radiation is not None:
            logger.info("Longwave radiation is obtained from the input file.")
            if (
                self.iniItems.meteoOptions.get(
                    "net_longwave_radiation_input_in_w_per_m2"
                )
                != "True"
            ):
                self.net_longwave_radiation = self.net_longwave_radiation / 1e6 / 0.0864

        # variables derived from the inputs, for all methods (e.g. also used by the crop model)

        # actual vapour pressure (Pa) from relative humidity (rh = e / e_sat)
        if self.vapour_pressure is None and self.relative_humidity is not None:
            logger.info("Estimating vapour pressure from humidity and temperature")
            saturatedVapourPressure = penman_monteith.getSaturatedVapourPressure(
                self.temperature
            )
            self.vapour_pressure = self.relative_humidity * saturatedVapourPressure

        # actual vapour pressure (Pa) from the dew point temperature
        if self.vapour_pressure is None and self.dewpoint_temperature_avg is not None:
            logger.info(
                "Estimating actual vapour pressure based on dew point temperature."
            )
            self.vapour_pressure = penman_monteith.getSaturatedVapourPressure(
                self.dewpoint_temperature_avg
            )

            # TODO: if dewpoint_temperature_avg is unavailable, should we use air_temperature_min?

        # wind speed (m.s-1) from its u and v components
        if (
            self.wind_speed_10m is None
            and self.wind_speed_10m_u_comp is not None
            and self.wind_speed_10m_v_comp is not None
        ):
            logger.info("Calculating wind speed based on their u and v components")
            self.wind_speed_10m = (
                self.wind_speed_10m_u_comp**2.0 + self.wind_speed_10m_v_comp**2.0
            ) ** 0.5

        # downward shortwave radiation from the net shortwave radiation and the albedo
        if (
            self.down_shortwave_radiation is None
            and self.net_shortwave_radiation is not None
            and self.albedo is not None
        ):
            logger.info("Shortwave radiation from net radiation and albedo")
            self.down_shortwave_radiation = self.net_shortwave_radiation / (
                pcr.spatial(pcr.scalar(1.0)) - self.albedo
            )

        # calculate or read referencePotET
        if self.refETPotMethod == "Hamon":

            logger.info(
                "Calculating reference potential evaporation based on the Hamon method"
            )

            self.referencePotET = hamon_et0.HamonPotET(
                self.temperature, pcr.scalar(currTimeStep.doy), self.latitudes
            )

        if self.refETPotMethod == "Penman-Monteith":

            logger.info("Calculating reference potential evaporation (Penman-Monteith)")

            # extraterrestrial radiation, if not given; needed for the Bristow-Campbell
            # shortwave radiation and the longwave radiation estimates
            if self.extraterestrial_radiation is None and (
                self.sw_rad_based_on_bristow_campbell
                or self.net_longwave_radiation is None
            ):

                logger.info("Estimating extraterrestrial radiation (Dingman, 2015)")

                # day angle (rad) from the julian day
                julian_day = currTimeStep.doy
                number_days = 365
                if calendar.isleap(currTimeStep.year):
                    number_days = 366
                day_angle = float(julian_day - 1) / number_days * 2 * math.pi

                solar_declination = sw_rad.compute_solar_declination(day_angle)

                eccentricity = sw_rad.compute_eccentricity(day_angle)

                # day length (hours)
                day_length = sw_rad.compute_day_length(
                    latitude=self.latitudes_in_radian,
                    solar_declination=solar_declination,
                )

                # extraterrestrial radiation (MJ.m-2.day-1)
                extraterestrial_radiation = sw_rad.compute_radsw_ext(
                    latitude=self.latitudes_in_radian,
                    solar_declination=solar_declination,
                    eccentricity=eccentricity,
                    day_length=day_length,
                    solar_constant=118.1,
                )
                # TODO: double check the deg and rad values

                # TODO: set solar_constant in the configuration file

                # extraterrestrial radiation (J.m-2.day-1), converted to W.m-2
                extraterestrial_radiation = extraterestrial_radiation * 1e6
                self.extraterestrial_radiation = (
                    extraterestrial_radiation / 1e6 / 0.0864
                )
                self.extraterestrial_radiation = pcr.max(
                    0.0, self.extraterestrial_radiation
                )

            # shortwave radiation estimated with Bristow-Campbell
            if self.sw_rad_based_on_bristow_campbell:

                logger.info("Shortwave radiation: Bristow-Campbell (Winslow, 2001)")

                # TODO: the shortwave radiation module must still be initialized every time step, as temp_annual and delta_temp_mean are defined in init

                # shortwave radiation class with solar constant = 118.1 MJ.m-2.day-1
                self.sw_rad_model = sw_rad.ShortwaveRadiation(
                    latitude=self.latitudes,
                    elevation=self.elevation_meteo,
                    temp_annual=self.avgAnnualTemperature,
                    delta_temp_mean=self.avgAnnualDiurnalDeltaTemp,
                    solar_constant=118.1,
                )

                # TODO: set solar_constant in the configuration file

                # sw_rad_model needs the radiation input in MJ.m-2.day-1 (given the solar constant = 118.1 MJ.m-2.day-1)
                extraterrestrial_rad_in_watt_per_m2 = self.extraterestrial_radiation
                extraterrestrial_rad = extraterrestrial_rad_in_watt_per_m2 * 0.0864

                self.sw_rad_model.update(
                    date=currTimeStep._currTimeFull,
                    prec_daily=self.precipitation,
                    temp_min_daily=self.air_temperature_min,
                    temp_max_daily=self.air_temperature_max,
                    temp_avg_daily=self.temperature,
                    dew_temperature=self.dewpoint_temperature_avg,
                    extraterrestrial_rad=extraterrestrial_rad,
                    relative_humidity=self.relative_humidity,
                )

                # values from the shortwave radiation model (J.m-2.day-1), converted to W.m-2
                down_shortwave_radiation = self.sw_rad_model.radsw_act * 1e6
                self.down_shortwave_radiation = down_shortwave_radiation / 1e6 / 0.0864
                self.down_shortwave_radiation = pcr.max(
                    0.0, self.down_shortwave_radiation
                )

            # longwave radiation estimated, if not given
            if self.net_longwave_radiation is None:

                logger.info(
                    "Longwave radiation is estimated from shortwave radiation, extraterestrial radiation, and actual vapour pressue"
                )

                # fraction of shortwave radiation (-)
                fractionShortWaveRadiation = pcr.cover(
                    pcr.min(
                        1.0,
                        self.down_shortwave_radiation / self.extraterestrial_radiation,
                    ),
                    0.0,
                )

                # net outgoing longwave radiation (W.m-2), FAO-56 Eq. 39
                self.net_longwave_radiation = penman_monteith.getLongWaveRadiation(
                    self.temperature,
                    self.vapour_pressure,
                    fractionShortWaveRadiation,
                    self.relative_humidity,
                )

            # net radiation (W.m-2) of the reference grass, FAO-56 Eqs. 38 and 40; may be negative
            reference_net_shortwave_radiation = self.down_shortwave_radiation * (
                1.0 - self.penman_monteith.albedo
            )
            self.net_radiation = (
                reference_net_shortwave_radiation - self.net_longwave_radiation
            )

            # referencePotET (m.day-1)
            self.referencePotET = self.penman_monteith.updatePotentialEvaporation(
                netRadiation=self.net_radiation,
                airTemperature=self.temperature,
                windSpeed=self.wind_speed_10m,
                atmosphericPressure=self.atmospheric_pressure,
                unsatVapPressure=self.vapour_pressure,
                relativeHumidity=self.relative_humidity,
                timeStepLength=86400,
            )

        # downscale referenceETPot (based on temperature)
        self.referencePotET_before_downscaling = self.referencePotET
        if self.downscaleReferenceETPotOption:
            self.downscaleReferenceETPot(
                currTimeStep,
                read_factor_from_file=self.using_daily_factor_for_downscaling,
            )

        # smoothing
        if self.forcingSmoothing:
            logger.debug("Forcing data are smoothed.")
            self.precipitation = pcr.windowaverage(
                self.precipitation, self.smoothingWindowsLength
            )
            self.temperature = pcr.windowaverage(
                self.temperature, self.smoothingWindowsLength
            )
            self.referencePotET = pcr.windowaverage(
                self.referencePotET, self.smoothingWindowsLength
            )

        # round temperature values to minimize numerical errors
        self.temperature = pcr.roundoff(self.temperature * 1000.0) / 1000.0

        # ignore snow by setting the temperature to 25 degC
        if self.ignore_snow:
            self.temperature = pcr.spatial(pcr.scalar(25.0))

        # precipitation and referencePotET must be positive
        self.precipitation = pcr.max(0.0, self.precipitation)
        self.referencePotET = pcr.max(0.0, self.referencePotET)

        # only define precipitation, temperature and referencePotET within the landmask (for reporting)
        self.precipitation = pcr.ifthen(self.landmask, self.precipitation)
        self.temperature = pcr.ifthen(self.landmask, self.temperature)
        self.referencePotET = pcr.ifthen(self.landmask, self.referencePotET)

        # update the long-term averages

        deltaAnnualPrecipitation = self.precipitation - self.avgAnnualPrecipitation
        self.avgAnnualPrecipitation = (
            self.avgAnnualPrecipitation
            + deltaAnnualPrecipitation
            / pcr.min(365.0, pcr.max(1.0, routing.timestepsToAvgDischarge))
        )
        self.avgAnnualPrecipitation = pcr.max(0.0, self.avgAnnualPrecipitation)

        deltaAnnualTemperature = self.temperature - self.avgAnnualTemperature
        self.avgAnnualTemperature = (
            self.avgAnnualTemperature
            + deltaAnnualTemperature
            / pcr.min(365.0, pcr.max(1.0, routing.timestepsToAvgDischarge))
        )

        if self.air_temperature_max is not None or self.air_temperature_min is not None:
            diurnalDeltaTemp = pcr.max(
                0.0, self.air_temperature_max - self.air_temperature_min
            )
        else:
            diurnalDeltaTemp = pcr.ifthen(pcr.pcrnot(self.landmask), pcr.scalar(0.0))
        deltaAnnualDiurnalDeltaTemp = diurnalDeltaTemp - self.avgAnnualDiurnalDeltaTemp
        self.avgAnnualDiurnalDeltaTemp = (
            self.avgAnnualDiurnalDeltaTemp
            + deltaAnnualDiurnalDeltaTemp
            / pcr.min(365.0, pcr.max(1.0, routing.timestepsToAvgDischarge))
        )
        self.avgAnnualDiurnalDeltaTemp = pcr.max(0.0, self.avgAnnualDiurnalDeltaTemp)

        if self.report:
            timeStamp = datetime.datetime(
                currTimeStep.year, currTimeStep.month, currTimeStep.day, 0
            )
            # daily netCDF output
            timestepPCR = currTimeStep.timeStepPCR
            if self.outDailyTotNC[0] != "None":
                for var in self.outDailyTotNC:
                    self.netcdfObj.data2NetCDF(
                        f"{self.outNCDir}/{var}_dailyTot.nc",
                        var,
                        pcr.pcr2numpy(self.__getattribute__(var), vos.MV),
                        timeStamp,
                        timestepPCR - 1,
                    )

            # monthly netCDF output: totals
            if self.outMonthTotNC[0] != "None":
                for var in self.outMonthTotNC:

                    # initialize at the start of the simulation or reset at the start of the month
                    if currTimeStep.timeStepPCR == 1 or currTimeStep.day == 1:
                        vars(self)[f"{var}MonthTot"] = pcr.scalar(0.0)

                    vars(self)[f"{var}MonthTot"] += vars(self)[var]

                    if currTimeStep.endMonth:
                        self.netcdfObj.data2NetCDF(
                            f"{self.outNCDir}/{var}_monthTot.nc",
                            var,
                            pcr.pcr2numpy(
                                self.__getattribute__(f"{var}MonthTot"), vos.MV
                            ),
                            timeStamp,
                            currTimeStep.monthIdx - 1,
                        )
            # averages
            if self.outMonthAvgNC[0] != "None":
                for var in self.outMonthAvgNC:
                    # only if no accumulator is defined
                    if var not in self.outMonthTotNC:

                        # initialize at the start of the simulation or reset at the start of the month
                        if currTimeStep.timeStepPCR == 1 or currTimeStep.day == 1:
                            vars(self)[f"{var}MonthTot"] = pcr.scalar(0.0)
                        vars(self)[f"{var}MonthTot"] += vars(self)[var]

                    if currTimeStep.endMonth:
                        vars(self)[f"{var}MonthAvg"] = (
                            vars(self)[f"{var}MonthTot"] / currTimeStep.day
                        )
                        self.netcdfObj.data2NetCDF(
                            f"{self.outNCDir}/{var}_monthAvg.nc",
                            var,
                            pcr.pcr2numpy(
                                self.__getattribute__(f"{var}MonthAvg"), vos.MV
                            ),
                            timeStamp,
                            currTimeStep.monthIdx - 1,
                        )
            # end of month
            if self.outMonthEndNC[0] != "None":
                for var in self.outMonthEndNC:
                    if currTimeStep.endMonth:
                        self.netcdfObj.data2NetCDF(
                            f"{self.outNCDir}/{var}_monthEnd.nc",
                            var,
                            pcr.pcr2numpy(self.__getattribute__(var), vos.MV),
                            timeStamp,
                            currTimeStep.monthIdx - 1,
                        )

            # yearly netCDF output: totals
            if self.outAnnuaTotNC[0] != "None":
                for var in self.outAnnuaTotNC:

                    # initialize at the start of the simulation or reset at the start of the year
                    if currTimeStep.timeStepPCR == 1 or currTimeStep.doy == 1:
                        vars(self)[f"{var}AnnuaTot"] = pcr.scalar(0.0)

                    vars(self)[f"{var}AnnuaTot"] += vars(self)[var]

                    if currTimeStep.endYear:
                        self.netcdfObj.data2NetCDF(
                            f"{self.outNCDir}/{var}_annuaTot.nc",
                            var,
                            pcr.pcr2numpy(
                                self.__getattribute__(f"{var}AnnuaTot"), vos.MV
                            ),
                            timeStamp,
                            currTimeStep.annuaIdx - 1,
                        )
            # averages
            if self.outAnnuaAvgNC[0] != "None":
                for var in self.outAnnuaAvgNC:
                    # only if no accumulator is defined
                    if var not in self.outAnnuaTotNC:
                        # initialize at the start of the simulation or reset at the start of the year
                        if currTimeStep.timeStepPCR == 1 or currTimeStep.doy == 1:
                            vars(self)[f"{var}AnnuaTot"] = pcr.scalar(0.0)
                        vars(self)[f"{var}AnnuaTot"] += vars(self)[var]
                    if currTimeStep.endYear:
                        vars(self)[f"{var}AnnuaAvg"] = (
                            vars(self)[f"{var}AnnuaTot"] / currTimeStep.doy
                        )
                        self.netcdfObj.data2NetCDF(
                            f"{self.outNCDir}/{var}_annuaAvg.nc",
                            var,
                            pcr.pcr2numpy(
                                self.__getattribute__(f"{var}AnnuaAvg"), vos.MV
                            ),
                            timeStamp,
                            currTimeStep.annuaIdx - 1,
                        )
            # end of year
            if self.outAnnuaEndNC[0] != "None":
                for var in self.outAnnuaEndNC:
                    if currTimeStep.endYear:
                        self.netcdfObj.data2NetCDF(
                            f"{self.outNCDir}/{var}_annuaEnd.nc",
                            var,
                            pcr.pcr2numpy(self.__getattribute__(var), vos.MV),
                            timeStamp,
                            currTimeStep.annuaIdx - 1,
                        )

    def downscalePrecipitation(
        self,
        currTimeStep,
        read_factor_from_file=False,
        useFactor=True,
        minCorrelationCriteria=0.85,
        drizzle_limit=0.001,
        considerCellArea=True,
    ):

        # TODO: add CorrelationCriteria to the config file
        if read_factor_from_file:

            doyStep = currTimeStep.doy
            if calendar.isleap(currTimeStep.year) and doyStep > 59:
                doyStep = doyStep - 1
            factor = vos.readDownscalingZarr(
                self.precip_downscaling_factor_file,
                doyStep,
                useDoy="Yes",
            )
            drizzle_limit = vos.readDownscalingZarr(
                self.precip_drydays_file,
                currTimeStep.month,
                useDoy="Yes",
            )

            self.precipitation = pcr.ifthenelse(
                self.precipitation > drizzle_limit, self.precipitation, 0.00
            )
            # TODO: use this one too?
            self.precipitation = self.precipitation * factor
            self.precipitation = pcr.max(0.0, self.precipitation)

        else:
            preSlope = 0.001 * vos.netcdf2PCRobjClone(
                self.precipLapseRateNC,
                dateInput=currTimeStep.month,
                useDoy="Yes",
                LatitudeLongitude=True,
            )
            preSlope = pcr.cover(preSlope, 0.0)
            preSlope = pcr.max(0.0, preSlope)

            preCriteria = vos.netcdf2PCRobjClone(
                self.precipitCorrelNC,
                dateInput=currTimeStep.month,
                useDoy="Yes",
                LatitudeLongitude=True,
            )
            preSlope = pcr.ifthenelse(
                preCriteria > minCorrelationCriteria, preSlope, 0.0
            )
            preSlope = pcr.cover(preSlope, 0.0)

            if useFactor:
                factor = pcr.max(0.0, self.precipitation + preSlope * self.anomalyDEM)

                # avoid zero factor
                min_limit = drizzle_limit
                factor = pcr.max(min_limit, factor)

                if considerCellArea:
                    factor = factor * self.cellArea

                factor = factor / pcr.areaaverage(factor, self.meteoDownscaleIds)

                # do not downscale drizzle
                factor = pcr.ifthenelse(
                    self.precipitation > drizzle_limit, factor, 1.00
                )

                factor = pcr.cover(factor, 1.0)

                self.precipitation = factor * self.precipitation
            else:
                self.precipitation = self.precipitation + preSlope * self.anomalyDEM

        self.precipitation = pcr.max(0.0, self.precipitation)

    def downscaleTemperature(
        self,
        currTimeStep,
        read_factor_from_file=False,
        useFactor=False,
        maxCorrelationCriteria=-0.75,
        zeroCelciusInKelvin=273.15,
        considerCellArea=True,
    ):

        # TODO: add CorrelationCriteria to the config file
        if read_factor_from_file:
            doyStep = currTimeStep.doy
            if calendar.isleap(currTimeStep.year) and doyStep > 59:
                doyStep = doyStep - 1
            factor = vos.readDownscalingZarr(
                self.temp_downscaling_factor_file,
                doyStep,
                useDoy="Yes",
            )
            self.temperature = self.temperature + factor

        else:
            tmpSlope = 1.000 * vos.netcdf2PCRobjClone(
                self.temperLapseRateNC,
                dateInput=currTimeStep.month,
                useDoy="Yes",
                LatitudeLongitude=True,
            )
            # must be negative
            tmpSlope = pcr.min(0.0, tmpSlope)
            tmpCriteria = vos.netcdf2PCRobjClone(
                self.temperatCorrelNC,
                dateInput=currTimeStep.month,
                useDoy="Yes",
                LatitudeLongitude=True,
            )
            tmpSlope = pcr.ifthenelse(
                tmpCriteria < maxCorrelationCriteria, tmpSlope, 0.0
            )
            tmpSlope = pcr.cover(tmpSlope, 0.0)

            if useFactor:

                temperatureInKelvin = self.temperature + zeroCelciusInKelvin
                factor = pcr.max(0.0, temperatureInKelvin + tmpSlope * self.anomalyDEM)
                if considerCellArea:
                    factor = factor * self.cellArea
                factor = factor / pcr.areaaverage(factor, self.meteoDownscaleIds)
                factor = pcr.cover(factor, 1.0)
                self.temperature = factor * temperatureInKelvin - zeroCelciusInKelvin
            else:
                self.temperature = self.temperature + tmpSlope * self.anomalyDEM

    def downscaleTemperatureFunction(
        self,
        currTimeStep,
        input_temperature,
        useFactor=False,
        maxCorrelationCriteria=-0.75,
        zeroCelciusInKelvin=273.15,
        considerCellArea=True,
    ):

        # TODO: add CorrelationCriteria to the config file

        tmpSlope = 1.000 * vos.netcdf2PCRobjClone(
            self.temperLapseRateNC,
            dateInput=currTimeStep.month,
            useDoy="Yes",
            LatitudeLongitude=True,
        )
        # must be negative
        tmpSlope = pcr.min(0.0, tmpSlope)
        tmpCriteria = vos.netcdf2PCRobjClone(
            self.temperatCorrelNC,
            dateInput=currTimeStep.month,
            useDoy="Yes",
            LatitudeLongitude=True,
        )
        tmpSlope = pcr.ifthenelse(tmpCriteria < maxCorrelationCriteria, tmpSlope, 0.0)
        tmpSlope = pcr.cover(tmpSlope, 0.0)

        if useFactor:
            temperatureInKelvin = input_temperature + zeroCelciusInKelvin
            factor = pcr.max(0.0, temperatureInKelvin + tmpSlope * self.anomalyDEM)
            if considerCellArea:
                factor = factor * self.cellArea
            factor = factor / pcr.areaaverage(factor, self.meteoDownscaleIds)
            factor = pcr.cover(factor, 1.0)
            output_temperature = factor * temperatureInKelvin - zeroCelciusInKelvin
        else:
            output_temperature = input_temperature + tmpSlope * self.anomalyDEM

        return output_temperature

    def downscaleReferenceETPot(
        self,
        currTimeStep,
        read_factor_from_file=False,
        zeroCelciusInKelvin=273.15,
        usingHamon=True,
        considerCellArea=True,
        min_limit=0.001,
    ):
        if read_factor_from_file:
            doyStep = currTimeStep.doy
            if calendar.isleap(currTimeStep.year) and doyStep > 59:
                doyStep = doyStep - 1
            factor = vos.readDownscalingZarr(
                self.evap_downscaling_factor_file,
                doyStep,
                useDoy="Yes",
            )
            self.referencePotET = self.referencePotET * factor

        else:
            if usingHamon:
                # factor based on the Hamon reference potential evaporation using the high-resolution temperature
                factor = hamon_et0.HamonPotET(
                    self.temperature, pcr.scalar(currTimeStep.doy), self.latitudes
                )
            else:
                # factor based on the high-resolution temperature (K)
                factor = self.temperature + zeroCelciusInKelvin

            factor = pcr.max(0.0, factor)

            # avoid zero factor
            factor = pcr.max(min_limit, factor)

            if considerCellArea:
                factor = factor * self.cellArea

            factor = factor / pcr.areaaverage(factor, self.meteoDownscaleIds)

            # do not downscale small values
            factor = pcr.ifthenelse(self.referencePotET > min_limit, factor, 1.00)

            factor = pcr.cover(factor, 1.0)

            self.referencePotET = pcr.max(0.0, factor * self.referencePotET)

    def read_forcings(self, currTimeStep):
        logger.info(f"Reading forcings for time {currTimeStep}")

        # RvB (13 Jul 2016): the hard-coded variable names of precipitation, temperature and
        # evapotranspiration are replaced by the netCDF variable names from the ini file

        # method to find the time indices in the precipitation netCDF file (default: None, or from the ini file)
        method_for_time_index = None
        method_for_time_index = "daily"
        if (
            "time_index_method_for_precipitation_netcdf" in self.iniItems.meteoOptions
            and self.iniItems.meteoOptions["time_index_method_for_precipitation_netcdf"]
            != "None"
        ):
            method_for_time_index = self.iniItems.meteoOptions[
                "time_index_method_for_precipitation_netcdf"
            ]

        netcdf_file_name = self.preFileNC

        if ("precipitation_file_per_month" in self.iniItems.meteoOptions) and (
            self.iniItems.meteoOptions["precipitation_file_per_month"] == "True"
        ):
            netcdf_file_name = monthly_file_name(
                self.preFileNC, int(currTimeStep.year), int(currTimeStep.month)
            )
            method_for_time_index = "daily_per_monthly_file"

        if self.precipitation_set_per_year:
            netcdf_file_name = self.preFileNC % (
                int(currTimeStep.year),
                int(currTimeStep.year),
            )

        if (
            self.using_daily_factor_for_downscaling
            and self.downscalePrecipitationOption
        ):
            self.precipitation = vos.readDownscalingMeteo(
                netcdf_file_name,
                "automatic",
                str(currTimeStep.fulldate),
                useDoy=method_for_time_index,
                LatitudeLongitude=True,
            )

        else:
            self.precipitation = vos.netcdf2PCRobjClone(
                netcdf_file_name,
                "automatic",
                str(currTimeStep.fulldate),
                useDoy=method_for_time_index,
                LatitudeLongitude=True,
            )

        # RvB (13 Jul 2016): apply the conversion constant and factor
        self.precipitation = self.preConst + self.preFactor * self.precipitation

        self.precipitation = pcr.max(0.0, self.precipitation)
        self.precipitation = pcr.cover(self.precipitation, 0.0)

        # ignore very small precipitation (below 0.00001 m/day or 0.01 kg.m-2.day-1)
        if self.usingDailyTimeStepForcingData and self.rounddownPrecipitation:
            self.precipitation = pcr.rounddown(self.precipitation * 100000.0) / 100000.0

        # method to find the time indices in the temperature netCDF file (default: None, or from the ini file)
        method_for_time_index = None
        method_for_time_index = "daily"
        if (
            "time_index_method_for_temperature_netcdf" in self.iniItems.meteoOptions
            and self.iniItems.meteoOptions["time_index_method_for_temperature_netcdf"]
            != "None"
        ):
            method_for_time_index = self.iniItems.meteoOptions[
                "time_index_method_for_temperature_netcdf"
            ]

        netcdf_file_name = self.tmpFileNC

        if ("temperature_file_per_month" in self.iniItems.meteoOptions) and (
            self.iniItems.meteoOptions["temperature_file_per_month"] == "True"
        ):
            netcdf_file_name = monthly_file_name(
                self.tmpFileNC, int(currTimeStep.year), int(currTimeStep.month)
            )
            method_for_time_index = "daily_per_monthly_file"

        if self.temperature_set_per_year:
            netcdf_file_name = self.tmpFileNC % (
                int(currTimeStep.year),
                int(currTimeStep.year),
            )

        if self.using_daily_factor_for_downscaling and self.downscaleTemperatureOption:
            self.temperature = vos.readDownscalingMeteo(
                netcdf_file_name,
                "automatic",
                str(currTimeStep.fulldate),
                useDoy=method_for_time_index,
                LatitudeLongitude=True,
            )

        else:
            self.temperature = vos.netcdf2PCRobjClone(
                netcdf_file_name,
                "automatic",
                str(currTimeStep.fulldate),
                useDoy=method_for_time_index,
                LatitudeLongitude=True,
            )

        # RvB (13 Jul 2016): apply the conversion constant and factor
        self.temperature = self.tmpConst + self.tmpFactor * self.temperature

        if self.refETPotMethod == "Input":

            # method to find the time indices in the reference potential ET netCDF file (default: None, or from the ini file)
            method_for_time_index = None
            method_for_time_index = "daily"
            if (
                "time_index_method_for_ref_pot_et_netcdf" in self.iniItems.meteoOptions
                and self.iniItems.meteoOptions[
                    "time_index_method_for_ref_pot_et_netcdf"
                ]
                != "None"
            ):
                method_for_time_index = self.iniItems.meteoOptions[
                    "time_index_method_for_ref_pot_et_netcdf"
                ]

            netcdf_file_name = self.etpFileNC

            if ("refETPotFileNC_file_per_month" in self.iniItems.meteoOptions) and (
                self.iniItems.meteoOptions["refETPotFileNC_file_per_month"] == "True"
            ):
                netcdf_file_name = monthly_file_name(
                    self.etpFileNC, int(currTimeStep.year), int(currTimeStep.month)
                )
                method_for_time_index = "daily_per_monthly_file"

            if self.temperature_set_per_year:
                netcdf_file_name = self.etpFileNC % (
                    int(currTimeStep.year),
                    int(currTimeStep.year),
                )

            if (
                self.using_daily_factor_for_downscaling
                and self.downscaleReferenceETPotOption
            ):
                self.referencePotET = vos.readDownscalingMeteo(
                    netcdf_file_name,
                    "automatic",
                    str(currTimeStep.fulldate),
                    useDoy=method_for_time_index,
                    LatitudeLongitude=True,
                )

            else:
                self.referencePotET = vos.netcdf2PCRobjClone(
                    netcdf_file_name,
                    "automatic",
                    str(currTimeStep.fulldate),
                    useDoy=method_for_time_index,
                    LatitudeLongitude=True,
                )

            # RvB (13 Jul 2016): apply the conversion constant and factor
            self.referencePotET = (
                self.refETPotConst + self.refETPotFactor * self.referencePotET
            )

        # extra meteo variables (needed for the Penman-Monteith method)
        for meteo_var_name in self.extra_meteo_var_names:
            vars(self)[meteo_var_name] = None
            if (
                meteo_var_name in self.iniItems.meteoOptions
                and self.iniItems.meteoOptions[meteo_var_name].endswith(
                    (".nc", ".nc4", ".nc3")
                )
            ):

                method_for_time_index = None
                method_for_time_index = "daily"
                netcdf_file_name = vos.getFullPath(
                    self.iniItems.meteoOptions[meteo_var_name], self.inputDir
                )
                vars(self)[meteo_var_name] = vos.netcdf2PCRobjClone(
                    ncFile=netcdf_file_name,
                    varName="automatic",
                    dateInput=str(currTimeStep.fulldate),
                    useDoy=method_for_time_index,
                )

                # apply the conversion factor and constant
                vars(self)[meteo_var_name] = (
                    vars(self)[f"consta_for_{meteo_var_name}"]
                    + vars(self)[f"factor_for_{meteo_var_name}"]
                    * vars(self)[meteo_var_name]
                )
