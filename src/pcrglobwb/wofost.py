from __future__ import annotations

import dataclasses
import datetime
import logging
import math
import pathlib as pl
import re
import tempfile
from collections.abc import Sequence

import numpy as np
import pcraster as pcr
import pymt_wofost

from pcrglobwb.crops import (
    CropLandCoverModel,
    CropMeteoVars,
    CropModel,
    CropOutputs,
    CropSoilParams,
    CropSoilVars,
    CropStates,
)

logger = logging.getLogger(__name__)

M_TO_CM = 1e2
CM_TO_M = 1e-2
PA_TO_HPA = 1e-2
SECONDS_PER_DAY = 86400.0  # W m-2 to J m-2 day-1
# PCR-GLOBWB wind speed is at 10 m, WOFOST's Penman equations use wind speed at 2 m:
# logarithmic wind profile of Allen et al. (1998), FAO-56 eq. 47
WIND_10M_TO_2M = 4.87 / math.log(67.8 * 10.0 - 5.42)
# Land cover parameters from the leaf area index (Sutanudjaja et al., 2011, A1, A25-26)
CANOPY_EXTINCTION_COEFFICIENT = 0.5  # cover fraction = 1 - exp(-k LAI)
INTERCEPTION_CAPACITY_PER_LAI = 0.0002  # m
CROP_KC_EXTINCTION_COEFFICIENT = 0.7
BARE_SOIL_CROP_KC = 0.2
FULL_COVER_CROP_KC = 1.2
# allowed difference between WOFOST's grid and the PCR-GLOBWB clone, in cells
GRID_TOLERANCE = 0.1
# BMI time reference: WOFOST's time unit is seconds since 1970-01-01 00:00:00
BMI_EPOCH = datetime.datetime(1970, 1, 1)
# value that WOFOST's get_value leaves unchanged in the cells where it does not grow the crop;
# not NaN, as get_value writes NaN in the other cells before emergence and after harvest
INACTIVE = -9999.0


def to_bmi(field: pcr.Field) -> np.ndarray:
    # PCRaster rows run north to south, WOFOST's grid rows south to north
    values = np.flipud(pcr.pcr2numpy(field, np.nan))
    return np.ascontiguousarray(values).ravel()


def from_bmi_time(seconds: float) -> datetime.date:
    return (BMI_EPOCH + datetime.timedelta(seconds=seconds)).date()


def set_config_option(config: str, key: str, value: str | None) -> str:
    # set an option of WOFOST's configuration text; None removes it
    config = re.sub(rf"(?m)^[ \t]*{key}[ \t].*\n?", "", config)
    return config if value is None else f"{key}\t{value}\n{config}"


# keys of WOFOST's configuration that hold a path: index of the path among the line's fields
PATH_FIELDS = {
    "MASK_FILE": 1,
    "CROP_FILE": 2,
    "MANAGEMENT_FILE": 1,
    "SOIL_FILE": 1,
    "SITE_FILE": 1,
    "DOMAIN_FILE": 2,
}


def resolve_config_paths(config: str, directory: pl.Path) -> str:
    # make the relative paths of WOFOST's configuration text relative to directory
    def resolve(match: re.Match) -> str:
        fields = re.split(r"(\s+)", match.group(0))
        index = 2 * PATH_FIELDS[fields[0]]
        if index < len(fields) and not pl.Path(fields[index]).is_absolute():
            fields[index] = str(directory / fields[index])
        return "".join(fields)

    keys = "|".join(PATH_FIELDS)
    return re.sub(rf"(?m)^(?:{keys})[ \t].*$", resolve, config)


class WofostAdapter(CropModel):
    # WOFOST keeps its state in global variables of the C library: one simulation at a time
    _running: WofostAdapter | None = None

    def __init__(
        self,
        config_file: str,
        start_date: datetime.date,
        end_date: datetime.date,
        output_directory: str,
        state_directory: str,
        monthly_states: bool = False,
        initial_states: CropStates | None = None,
        input_directory: str | None = None,
    ):
        if WofostAdapter._running is not None:
            raise RuntimeError(
                "a WOFOST simulation is still running: finalize it before starting another"
            )

        self.model = pymt_wofost.WOFOST()
        self.config_file = pl.Path(config_file)
        self.output_directory = pl.Path(output_directory)
        self.state_directory = pl.Path(state_directory)

        self.component_name = self.model.get_component_name()
        logger.info(
            f"Initializing {self.component_name} with configuration file {self.config_file}, "
            f"from {start_date} to {end_date}, output to {self.output_directory}"
        )

        if not self.config_file.is_file():
            raise FileNotFoundError(
                f"WOFOST configuration file does not exist: {config_file}"
            )
        config = self.config_file.read_text()
        if input_directory is not None:
            config = resolve_config_paths(config, pl.Path(input_directory))
        # WOFOST does not create parent directories
        self.output_directory.mkdir(parents=True, exist_ok=True)
        self.state_directory.mkdir(parents=True, exist_ok=True)
        # the coupling sets the simulation period, output and states to those of PCR-GLOBWB
        options = {
            "START_DATE": start_date.isoformat(),
            "END_DATE": end_date.isoformat(),
            "OUTPUT_DIRECTORY": str(self.output_directory),
            "STATE_DIRECTORY": str(self.state_directory),
            "STATE_INTERVAL": "MONTHLY" if monthly_states else "YEARLY",
            "RESTART_DIRECTORY": None,
            "RESTART_DATE": None,
        }
        if initial_states is not None:
            self.check_states(initial_states)
            logger.info(
                f"{self.component_name} starts from the states of {initial_states.date} "
                f"in {initial_states.directory}"
            )
            options["RESTART_DIRECTORY"] = str(initial_states.directory)
            options["RESTART_DATE"] = initial_states.date.isoformat()
        for key, value in options.items():
            config = set_config_option(config, key, value)

        with tempfile.NamedTemporaryFile("w", suffix=".ini") as temp_file:
            temp_file.write(config)
            temp_file.flush()
            self.model.initialize(temp_file.name)
        WofostAdapter._running = self

        self.check_grid()

    def finalize(self):
        if WofostAdapter._running is not self:
            return
        logger.info(f"Finalizing {self.component_name}")
        # WOFOST's current time is the day after the last simulated one
        last_date = from_bmi_time(self.model.get_current_time()) - datetime.timedelta(
            days=1
        )
        self.model.finalize()
        WofostAdapter._running = None
        self.states = CropStates(str(self.state_directory), last_date)
        logger.info(
            f"{self.component_name} saved its states of {last_date} in {self.state_directory}"
        )

    @staticmethod
    def check_states(states: CropStates):
        # an error within WOFOST ends the process without a traceback
        if not any(pl.Path(states.directory).glob(f"*_{states.date}.nc")):
            raise FileNotFoundError(
                f"no WOFOST states of {states.date} in {states.directory}"
            )

    def check_grid(self):
        # all WOFOST variables are on the same grid
        grid = self.model.get_var_grid("in_precipitation")
        rank = self.model.get_grid_rank(grid)
        if rank != 2:
            raise ValueError(f"WOFOST's grid has rank {rank}, PCR-GLOBWB's grid 2")

        shape = np.zeros(rank, dtype=np.intc)
        spacing = np.zeros(rank, dtype=np.float64)
        origin = np.zeros(rank, dtype=np.float64)
        self.model.get_grid_shape(grid, shape)
        self.model.get_grid_spacing(grid, spacing)
        self.model.get_grid_origin(grid, origin)

        clone = pcr.clone()
        cell_size = clone.cellSize()
        clone_shape = (clone.nrRows(), clone.nrCols())
        clone_origin = (
            clone.north() - (clone.nrRows() - 0.5) * cell_size,
            clone.west() + 0.5 * cell_size,
        )

        tolerance = GRID_TOLERANCE * cell_size
        if (
            tuple(shape) != clone_shape
            or not np.allclose(spacing, cell_size, rtol=0.0, atol=tolerance)
            or not np.allclose(origin, clone_origin, rtol=0.0, atol=tolerance)
        ):
            raise ValueError(
                "WOFOST's grid (MASK_FILE) does not match the PCR-GLOBWB clone: "
                f"shape {tuple(shape)} vs {clone_shape}, cell size {spacing[0]} vs "
                f"{cell_size}, south-west cell centre (lat, lon) {tuple(origin)} vs "
                f"{clone_origin}"
            )

    def set_meteo(self, meteo: CropMeteoVars):
        fields = {f.name: getattr(meteo, f.name) for f in dataclasses.fields(meteo)}
        unavailable = [name for name, field in fields.items() if field is None]
        if unavailable:
            raise ValueError(
                f"WOFOST needs meteo variables that are not available: {unavailable}; "
                "give them as files in meteoOptions, or let Penman-Monteith derive them"
            )

        # name: PCR-GLOBWB variable converted to WOFOST units
        forcing = {
            "in_precipitation": meteo.precipitation * M_TO_CM,  # cm day-1
            "in_minimum_temperature": meteo.minimum_temperature,  # degC
            "in_maximum_temperature": meteo.maximum_temperature,  # degC
            "in_wind_speed": meteo.wind_speed * WIND_10M_TO_2M,  # m s-1 at 2m
            "in_shortwave_radiation": meteo.shortwave_radiation
            * SECONDS_PER_DAY,  # J m-2 day-1
            "in_vapor_pressure": meteo.vapour_pressure * PA_TO_HPA,  # hPa
        }

        for name, field in forcing.items():
            self.model.set_value(name, to_bmi(field))

    def update(self, date: datetime.date):
        current = from_bmi_time(self.model.get_current_time())
        end = from_bmi_time(self.model.get_end_time())
        if current != date:
            raise RuntimeError(f"WOFOST is at {current}, PCR-GLOBWB at {date}")
        if date > end:
            raise RuntimeError(f"PCR-GLOBWB runs past WOFOST's end date {end}")
        self.model.update()


class WofostLandCoverAdapter(CropLandCoverModel):

    def __init__(self, name: str):
        self.name = name
        self.model = None

        clone = pcr.clone()
        self.shape = (clone.nrRows(), clone.nrCols())

        self.depths: list[pcr.Field] = []
        self.saturated_moistures: list[pcr.Field] = []
        self.residual_moistures: list[pcr.Field] = []
        self.field_capacities: list[pcr.Field] = []
        self.wilting_points: list[pcr.Field] = []

        # WOFOST outputs of the last get_outputs, in PCR-GLOBWB units
        self.outputs: CropOutputs | None = None

    def setup(self, model: WofostAdapter):
        self.model = model.model

    def get_active_cells(self) -> pcr.Field:
        assert self.model is not None

        # get_value only writes the cells where WOFOST grows the crop
        values = np.full(self.shape, INACTIVE, dtype=np.float32)
        try:
            self.model.get_value(f"{self.name}_out_development_stage", values)
        except RuntimeError as error:
            raise ValueError(
                f"WOFOST has no crop {self.name}: wofostCropName must match a "
                "CROP_NAME in the WOFOST configuration"
            ) from error
        active = np.flipud(values != INACTIVE)
        if not active.any():
            logger.warning(f"WOFOST grows {self.name} in no cell")
        else:
            logger.info(f"WOFOST grows {self.name} in {int(active.sum())} cells")
        return pcr.numpy2pcr(
            pcr.Boolean, np.ascontiguousarray(active, dtype=np.uint8), 255
        )

    def set_soil_params(self, params: Sequence[CropSoilParams]):
        assert self.model is not None

        # Effective saturation (-) to volumetric moisture (m3 m-3)
        def volumetric(p: CropSoilParams, saturation: pcr.Field) -> pcr.Field:
            return p.residual_moisture + saturation * (
                p.saturated_moisture - p.residual_moisture
            )

        # Store the layer properties; set_soil_vars averages them over the root zone
        self.depths = [p.thickness for p in params]
        self.saturated_moistures = [p.saturated_moisture for p in params]
        self.residual_moistures = [p.residual_moisture for p in params]
        self.field_capacities = [
            volumetric(p, p.effective_saturation_at_field_capacity) for p in params
        ]
        self.wilting_points = [
            volumetric(p, p.effective_saturation_at_wilting_point) for p in params
        ]

        # the soil depth limits the roots, in place of the site's RDMSOL
        self.model.set_value(
            f"{self.name}_in_soil_max_rooting_depth", to_bmi(sum(self.depths) * M_TO_CM)
        )

    def set_soil_vars(self, vars: Sequence[CropSoilVars]):
        assert self.model is not None

        # Root depth of the previous day; without roots, use the top layer
        root_depth = self.depths[0]
        if self.outputs is not None:
            root_depth = pcr.max(pcr.cover(self.outputs.root_depth, 0.0), root_depth)

        # Rooted thickness (m) per layer
        rooted = []
        layer_top = 0.0
        for depth in self.depths:
            rooted.append(pcr.max(0.0, pcr.min(depth, root_depth - layer_top)))
            layer_top = layer_top + depth

        # name: PCR-GLOBWB layer values, averaged over the root zone weighted by
        # rooted thickness; m3 m-3 equals WOFOST's cm cm-3, so no unit conversion
        soil = {
            f"{self.name}_in_soil_saturated": self.saturated_moistures,
            f"{self.name}_in_soil_field_capacity": self.field_capacities,
            f"{self.name}_in_soil_wilting_point": self.wilting_points,
            # storage above residual (m) to volumetric moisture (m3 m-3)
            f"{self.name}_in_soil_saturation": [
                r + v.storage / d
                for v, d, r in zip(
                    vars, self.depths, self.residual_moistures, strict=True
                )
            ],
        }

        depth = sum(rooted)
        for name, layers in soil.items():
            field = sum(v * r for v, r in zip(layers, rooted, strict=True)) / depth
            self.model.set_value(name, to_bmi(field))

    def get_outputs(self) -> CropOutputs:
        assert self.model is not None

        names = [
            "out_root_depth",
            "out_leaf_area_index",
            "out_max_transpiration",
            "out_max_soil_evaporation",
            "out_water_stress",
            "out_development_stage",
            "out_soil_water_depletion_fraction",
        ]

        # WOFOST only writes the cells where it grows the crop; the rest stays NaN
        outputs = {}
        for name in names:
            values = np.full(self.shape, np.nan, dtype=np.float32)
            self.model.get_value(f"{self.name}_{name}", values)
            values = np.flipud(values)
            outputs[name] = pcr.numpy2pcr(
                pcr.Scalar, np.ascontiguousarray(values), np.nan
            )

        # WOFOST variable converted to PCR-GLOBWB units
        lai = outputs["out_leaf_area_index"]  # m2 m-2
        self.outputs = CropOutputs(
            root_depth=outputs["out_root_depth"] * CM_TO_M,  # m
            crop_coefficient=BARE_SOIL_CROP_KC
            + (FULL_COVER_CROP_KC - BARE_SOIL_CROP_KC)
            * (1.0 - pcr.exp(-CROP_KC_EXTINCTION_COEFFICIENT * lai)),  # -
            cover_fraction=1.0 - pcr.exp(-CANOPY_EXTINCTION_COEFFICIENT * lai),  # -
            interception_capacity=INTERCEPTION_CAPACITY_PER_LAI * lai,  # m
            potential_transpiration=outputs["out_max_transpiration"]
            * CM_TO_M,  # m day-1
            potential_bare_soil_evaporation=outputs["out_max_soil_evaporation"]
            * CM_TO_M,  # m day-1
            water_stress=outputs["out_water_stress"],  # -
            development_stage=outputs["out_development_stage"],  # -
            adjusted_depletion_factor=outputs["out_soil_water_depletion_fraction"],  # -
        )
        return self.outputs
