netcdf_short_name = {}
netcdf_unit = {}
netcdf_weekly_total_unit = {}
netcdf_monthly_total_unit = {}
netcdf_yearly_total_unit = {}
netcdf_standard_name = {}
netcdf_long_name = {}
description = {}
comment = {}
latex_symbol = {}
pcr_short_name = {}

pcrglobwb_variable_name = "actualET"
netcdf_short_name[pcrglobwb_variable_name] = "land_surface_evaporation"
netcdf_unit[pcrglobwb_variable_name] = "m.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m.year-1"
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None
pcr_short_name[pcrglobwb_variable_name] = "eact"

pcrglobwb_variable_name = "precipitation"
netcdf_short_name[pcrglobwb_variable_name] = "precipitation"
netcdf_unit[pcrglobwb_variable_name] = "m.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m.year-1"
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None
pcr_short_name[pcrglobwb_variable_name] = "pr"

pcrglobwb_variable_name = "temperature"
netcdf_short_name[pcrglobwb_variable_name] = "temperature"
netcdf_unit[pcrglobwb_variable_name] = "degrees Celcius"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = "mean_air_temperature"
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None
pcr_short_name[pcrglobwb_variable_name] = "ta"

pcrglobwb_variable_name = "referencePotET"
netcdf_short_name[pcrglobwb_variable_name] = "reference_potential_evaporation"
netcdf_unit[pcrglobwb_variable_name] = "m.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m.year-1"
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None
pcr_short_name[pcrglobwb_variable_name] = "e0p"

pcrglobwb_variable_name = "totalLandSurfacePotET"
netcdf_short_name[pcrglobwb_variable_name] = "land_surface_potential_evaporation"
netcdf_unit[pcrglobwb_variable_name] = "m.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m.year-1"
netcdf_long_name[pcrglobwb_variable_name] = (
    "total_potential_evaporation_and_transpiration_at_land_surface"
)
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = (
    "Not including water bodies. Values given are over the entire cell area."
)
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "totLandSurfaceActuaET"
netcdf_short_name[pcrglobwb_variable_name] = "land_surface_actual_evaporation"
netcdf_unit[pcrglobwb_variable_name] = "m.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m.year-1"
netcdf_long_name[pcrglobwb_variable_name] = (
    "total_actual_evaporation_and_transpiration_at_land_surface"
)
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = (
    "Not including water bodies. Values given are over the entire cell area."
)
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "fractionLandSurfaceET"
netcdf_short_name[pcrglobwb_variable_name] = "land_surface_evaporation_fraction"
netcdf_unit[pcrglobwb_variable_name] = "1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = (
    "ratio_between_actual_and_potential_values_of_evaporation_and_transpiration_at_land_surface"
)
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = "Not including water bodies."
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "interceptStor"
netcdf_short_name[pcrglobwb_variable_name] = "interception_storage"
netcdf_unit[pcrglobwb_variable_name] = "m"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None
pcr_short_name[pcrglobwb_variable_name] = "intstor"

pcrglobwb_variable_name = "snowCoverSWE"
netcdf_short_name[pcrglobwb_variable_name] = "snow_water_equivalent"
netcdf_unit[pcrglobwb_variable_name] = "m"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = "snow_cover_in_water_equivalent_amount"
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None
pcr_short_name[pcrglobwb_variable_name] = "snowcov"

pcrglobwb_variable_name = "snowFreeWater"
netcdf_short_name[pcrglobwb_variable_name] = "snow_free_water"
netcdf_unit[pcrglobwb_variable_name] = "m"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = "liquid_water_within_snowpack"
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None
pcr_short_name[pcrglobwb_variable_name] = "snowliq"

pcrglobwb_variable_name = "topWaterLayer"
netcdf_short_name[pcrglobwb_variable_name] = "top_water_layer"
netcdf_unit[pcrglobwb_variable_name] = "m"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = "water_layer_storage_above_soil"
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "storUppTotal"
netcdf_short_name[pcrglobwb_variable_name] = "upper_soil_storage"
netcdf_unit[pcrglobwb_variable_name] = "m"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
# upper 30 cm of soil
netcdf_long_name[pcrglobwb_variable_name] = "upper_soil_storage"
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None
pcr_short_name[pcrglobwb_variable_name] = "sUpp"

pcrglobwb_variable_name = "storUpp000005"
netcdf_short_name[pcrglobwb_variable_name] = "upper_soil_storage_5cm"
netcdf_unit[pcrglobwb_variable_name] = "m"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = (
    # upper 5 cm of soil
    "upper_soil_storage_5cm"
)
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "storUpp005030"
netcdf_short_name[pcrglobwb_variable_name] = "upper_soil_storage_5_30cm"
netcdf_unit[pcrglobwb_variable_name] = "m"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = (
    # 5 to 30 cm of soil
    "upper_soil_storage_5_30cm"
)
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "storLow030150"
netcdf_short_name[pcrglobwb_variable_name] = "lower_soil_storage_30_150cm"
netcdf_unit[pcrglobwb_variable_name] = "m"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = (
    # 30 to 150 cm of soil
    "lower_soil_storage_30_150cm"
)
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "storLowTotal"
netcdf_short_name[pcrglobwb_variable_name] = "lower_soil_storage"
netcdf_unit[pcrglobwb_variable_name] = "m"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = (
    # 30 to 150 cm of soil
    "lower_soil_storage"
)
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None
pcr_short_name[pcrglobwb_variable_name] = "sLow"

pcrglobwb_variable_name = "interceptEvap"
netcdf_short_name[pcrglobwb_variable_name] = "interception_evaporation"
netcdf_unit[pcrglobwb_variable_name] = "m.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m.year-1"
netcdf_long_name[pcrglobwb_variable_name] = "evaporation_from_interception_storage"
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None
pcr_short_name[pcrglobwb_variable_name] = "int_evap"

pcrglobwb_variable_name = "actSnowFreeWaterEvap"
netcdf_short_name[pcrglobwb_variable_name] = "snow_free_water_evaporation"
netcdf_unit[pcrglobwb_variable_name] = "m.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m.year-1"
netcdf_long_name[pcrglobwb_variable_name] = (
    "evaporation_from_liquid_water_within_snowpack"
)
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None
pcr_short_name[pcrglobwb_variable_name] = "scf_evap"

pcrglobwb_variable_name = "topWaterLayerEvap"
netcdf_short_name[pcrglobwb_variable_name] = "top_water_layer_evaporation"
netcdf_unit[pcrglobwb_variable_name] = "m.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m.year-1"
netcdf_long_name[pcrglobwb_variable_name] = (
    "evaporation_from_water_layer_storage_above_soil"
)
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "actBareSoilEvap"
netcdf_short_name[pcrglobwb_variable_name] = "bare_soil_evaporation"
netcdf_unit[pcrglobwb_variable_name] = "m.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m.year-1"
netcdf_long_name[pcrglobwb_variable_name] = "actual_soil_evaporation"
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None
pcr_short_name[pcrglobwb_variable_name] = "esact"

pcrglobwb_variable_name = "actTranspiTotal"
netcdf_short_name[pcrglobwb_variable_name] = "total_transpiration"
netcdf_unit[pcrglobwb_variable_name] = "m.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m.year-1"
netcdf_long_name[pcrglobwb_variable_name] = (
    "total_plant_transpiration_from_entire_soil_storages"
)
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None
pcr_short_name[pcrglobwb_variable_name] = "tact"

pcrglobwb_variable_name = "actTranspiUppTotal"
netcdf_short_name[pcrglobwb_variable_name] = "upper_soil_transpiration"
netcdf_unit[pcrglobwb_variable_name] = "m.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m.year-1"
netcdf_long_name[pcrglobwb_variable_name] = (
    "total_plant_transpiration_from_upper_soil_storage(s)"
)
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None
pcr_short_name[pcrglobwb_variable_name] = "tactUpp"

pcrglobwb_variable_name = "actTranspiLowTotal"
netcdf_short_name[pcrglobwb_variable_name] = "lower_soil_transpiration"
netcdf_unit[pcrglobwb_variable_name] = "m.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m.year-1"
netcdf_long_name[pcrglobwb_variable_name] = (
    "total_plant_transpiration_from_lower_soil_storage"
)
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None
pcr_short_name[pcrglobwb_variable_name] = "tactLow"

pcrglobwb_variable_name = "directRunoff"
netcdf_short_name[pcrglobwb_variable_name] = "direct_runoff"
netcdf_unit[pcrglobwb_variable_name] = "m.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m.year-1"
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None
pcr_short_name[pcrglobwb_variable_name] = "qDr"

pcrglobwb_variable_name = "interflowTotal"
netcdf_short_name[pcrglobwb_variable_name] = "interflow"
netcdf_unit[pcrglobwb_variable_name] = "m.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m.year-1"
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None
pcr_short_name[pcrglobwb_variable_name] = "qSf"

pcrglobwb_variable_name = "baseflow"
netcdf_short_name[pcrglobwb_variable_name] = "baseflow"
netcdf_unit[pcrglobwb_variable_name] = "m.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m.year-1"
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None
pcr_short_name[pcrglobwb_variable_name] = "qBf"

pcrglobwb_variable_name = "infiltration"
netcdf_short_name[pcrglobwb_variable_name] = "infiltration"
netcdf_unit[pcrglobwb_variable_name] = "m.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m.year-1"
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None
pcr_short_name[pcrglobwb_variable_name] = "infl"

pcrglobwb_variable_name = "gwRecharge"
netcdf_short_name[pcrglobwb_variable_name] = "groundwater_recharge"
netcdf_unit[pcrglobwb_variable_name] = "m.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m.year-1"
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = (
    "negative values indicating (net) capillary rise from groundater store ; not including infiltration from surface water bodies"
)
latex_symbol[pcrglobwb_variable_name] = None
pcr_short_name[pcrglobwb_variable_name] = "rch"

pcrglobwb_variable_name = "gwNetCapRise"
netcdf_short_name[pcrglobwb_variable_name] = "groundwater_capillary_rise"
netcdf_unit[pcrglobwb_variable_name] = "m.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m.year-1"
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = (
    "values (positive) indicating (net) capillary rise from groundater store; only positive values given to the field."
)
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "irrGrossDemand"
netcdf_short_name[pcrglobwb_variable_name] = "irrigation_gross_demand"
netcdf_unit[pcrglobwb_variable_name] = "m.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m.year-1"
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = "not including water consumption for livestock"
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "irrGrossDemandVolume"
netcdf_short_name[pcrglobwb_variable_name] = "irrigation_gross_demand_volume"
netcdf_unit[pcrglobwb_variable_name] = "m3.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m3.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m3.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m3.year-1"
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = "not including water consumption for livestock"
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "nonIrrGrossDemand"
netcdf_short_name[pcrglobwb_variable_name] = "non_irrigation_gross_demand"
netcdf_unit[pcrglobwb_variable_name] = "m.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m.year-1"
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "domesticGrossDemand"
netcdf_short_name[pcrglobwb_variable_name] = "domestic_gross_demand"
netcdf_unit[pcrglobwb_variable_name] = "m.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m.year-1"
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "industryGrossDemand"
netcdf_short_name[pcrglobwb_variable_name] = "industry_gross_demand"
netcdf_unit[pcrglobwb_variable_name] = "m.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m.year-1"
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "livestockGrossDemand"
netcdf_short_name[pcrglobwb_variable_name] = "livestock_gross_demand"
netcdf_unit[pcrglobwb_variable_name] = "m.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m.year-1"
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "manufactureGrossDemand"
netcdf_short_name[pcrglobwb_variable_name] = "manufacture_gross_demand"
netcdf_unit[pcrglobwb_variable_name] = "m.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m.year-1"
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "thermoelectricGrossDemand"
netcdf_short_name[pcrglobwb_variable_name] = "thermoelectric_gross_demand"
netcdf_unit[pcrglobwb_variable_name] = "m.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m.year-1"
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "nonIrrGrossDemandVolume"
netcdf_short_name[pcrglobwb_variable_name] = "non_irrigation_gross_demand_volume"
netcdf_unit[pcrglobwb_variable_name] = "m3.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m3.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m3.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m3.year-1"
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "totalGrossDemand"
netcdf_short_name[pcrglobwb_variable_name] = "total_gross_demand"
netcdf_unit[pcrglobwb_variable_name] = "m.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m.year-1"
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "totalGrossDemandVolume"
netcdf_short_name[pcrglobwb_variable_name] = "total_gross_demand_volume"
netcdf_unit[pcrglobwb_variable_name] = "m3.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m3.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m3.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m3.year-1"
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "satAreaFrac"
netcdf_short_name[pcrglobwb_variable_name] = "saturated_area_fraction"
netcdf_unit[pcrglobwb_variable_name] = "1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "satDegUpp"
netcdf_short_name[pcrglobwb_variable_name] = "upper_soil_saturation_degree"
netcdf_unit[pcrglobwb_variable_name] = "1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "satDegLow"
netcdf_short_name[pcrglobwb_variable_name] = "lower_soil_saturation_degree"
netcdf_unit[pcrglobwb_variable_name] = "1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "satDegLow"
netcdf_short_name[pcrglobwb_variable_name] = "lower_soil_saturation_degree"
netcdf_unit[pcrglobwb_variable_name] = "1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "satDegTotal"
netcdf_short_name[pcrglobwb_variable_name] = (
    "soil_saturation_degree_for_the_entire_soil_layers"
)
netcdf_unit[pcrglobwb_variable_name] = "1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "storGroundwater"
netcdf_short_name[pcrglobwb_variable_name] = "groundwater_storage"
netcdf_unit[pcrglobwb_variable_name] = "m"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = "non_fossil_groundwater_storage"
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None
pcr_short_name[pcrglobwb_variable_name] = "sGw"

pcrglobwb_variable_name = "storGroundwaterFossil"
netcdf_short_name[pcrglobwb_variable_name] = "fossil_groundwater_storage"
netcdf_unit[pcrglobwb_variable_name] = "m"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "storGroundwaterTotal"
netcdf_short_name[pcrglobwb_variable_name] = "total_groundwater_storage"
netcdf_unit[pcrglobwb_variable_name] = "m"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = "Non fossil and fossil groundwater storage."
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "surfaceWaterAbstraction"
netcdf_short_name[pcrglobwb_variable_name] = "surface_water_abstraction"
netcdf_unit[pcrglobwb_variable_name] = "m.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m.year-1"
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "surfaceWaterAbstractionVolume"
netcdf_short_name[pcrglobwb_variable_name] = "surface_water_abstraction_volume"
netcdf_unit[pcrglobwb_variable_name] = "m3.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m3.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m3.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m3.year-1"
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "nonFossilGroundwaterAbstraction"
netcdf_short_name[pcrglobwb_variable_name] = "non_fossil_groundwater_abstraction"
netcdf_unit[pcrglobwb_variable_name] = "m.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m.year-1"
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "fossilGroundwaterAbstraction"
netcdf_short_name[pcrglobwb_variable_name] = "fossil_groundwater_abstraction"
netcdf_unit[pcrglobwb_variable_name] = "m.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m.year-1"
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "totalGroundwaterAbstraction"
netcdf_short_name[pcrglobwb_variable_name] = "total_groundwater_abstraction"
netcdf_unit[pcrglobwb_variable_name] = "m.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m.year-1"
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = "Non fossil and fossil groundwater abstraction."
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "totalGroundwaterAbstractionVolume"
netcdf_short_name[pcrglobwb_variable_name] = "total_groundwater_abstraction_volume"
netcdf_unit[pcrglobwb_variable_name] = "m3.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m3.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m3.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m3.year-1"
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = "Non fossil and fossil groundwater abstraction."
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "desalinationAbstraction"
netcdf_short_name[pcrglobwb_variable_name] = "desalination_source_abstraction"
netcdf_unit[pcrglobwb_variable_name] = "m.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m.year-1"
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "desalinationAbstractionVolume"
netcdf_short_name[pcrglobwb_variable_name] = "desalination_source_abstraction_volume"
netcdf_unit[pcrglobwb_variable_name] = "m3.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m3.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m3.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m3.year-1"
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "totalAbstraction"
netcdf_short_name[pcrglobwb_variable_name] = "total_abstraction"
netcdf_unit[pcrglobwb_variable_name] = "m.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m.year-1"
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = (
    "Total abstraction from all water sources: surface water, non fossil groundwater and other water sources (e.g. fossil groundwater, desalinisation)."
)
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "fracSurfaceWaterAllocation"
netcdf_short_name[pcrglobwb_variable_name] = "fraction_of_surface_water_allocation"
netcdf_unit[pcrglobwb_variable_name] = "1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = (
    "Values equal to 1 indicate either 100% allocation (from surface water) or zero water demand."
)
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "fracNonFossilGroundwaterAllocation"
netcdf_short_name[pcrglobwb_variable_name] = (
    "fraction_of_non_fossil_groundwater_allocation"
)
netcdf_unit[pcrglobwb_variable_name] = "1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = (
    "Values equal to 0 indicate either zero allocation or zero water demand."
)
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "fracOtherWaterSourceAllocation"
netcdf_short_name[pcrglobwb_variable_name] = "fraction_of_other_water_source_allocation"
netcdf_unit[pcrglobwb_variable_name] = "1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = (
    "Values equal to 0 indicate either zero allocation or zero water demand."
)
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "fracDesalinatedWaterAllocation"
netcdf_short_name[pcrglobwb_variable_name] = "fraction_of_desalinated_water_allocation"
netcdf_unit[pcrglobwb_variable_name] = "1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = (
    "Values equal to 0 indicate either zero allocation or zero water demand."
)
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "totalFracWaterSourceAllocation"
netcdf_short_name[pcrglobwb_variable_name] = "total_fraction_water_allocation"
netcdf_unit[pcrglobwb_variable_name] = "1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = (
    "All values must be equal to 1. Otherwise, water balance errors."
)
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "waterBodyActEvaporation"
netcdf_short_name[pcrglobwb_variable_name] = "water_body_actual_evaporation"
netcdf_unit[pcrglobwb_variable_name] = "m.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m.year-1"
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = (
    "Flux values given are over the entire cell area (not only over surface water body fraction)."
)
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "waterBodyPotEvaporation"
netcdf_short_name[pcrglobwb_variable_name] = "water_body_potential_evaporation"
netcdf_unit[pcrglobwb_variable_name] = "m.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m.year-1"
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = (
    "Flux values given are over the entire cell area (not only over surface water body fraction)."
)
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "fractionWaterBodyEvaporation"
netcdf_short_name[pcrglobwb_variable_name] = "water_body_evaporation_fraction"
netcdf_unit[pcrglobwb_variable_name] = "1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = (
    "ratio_between_actual_and_potential_values_of_evaporation_and_transpiration_at_surface_water_bodies"
)
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "totalEvaporation"
netcdf_short_name[pcrglobwb_variable_name] = "total_evaporation"
netcdf_unit[pcrglobwb_variable_name] = "m.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m.year-1"
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = "Including from water bodies."
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "totalPotentialEvaporation"
netcdf_short_name[pcrglobwb_variable_name] = "total_potential_evaporation"
netcdf_unit[pcrglobwb_variable_name] = "m.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m.year-1"
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = "Including from water bodies."
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "fractionTotalEvaporation"
netcdf_short_name[pcrglobwb_variable_name] = "total_evaporation_fraction"
netcdf_unit[pcrglobwb_variable_name] = "1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = (
    "ratio_between_actual_and_potential_values_of_total_evaporation"
)
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = "Including from water bodies."
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "runoff"
netcdf_short_name[pcrglobwb_variable_name] = "land_surface_runoff"
netcdf_unit[pcrglobwb_variable_name] = "m.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m.year-1"
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = (
    "direct_runoff + interflow + baseflow, but not including local runoff from water bodies."
)
latex_symbol[pcrglobwb_variable_name] = None
pcr_short_name[pcrglobwb_variable_name] = "qLoc"

pcrglobwb_variable_name = "accuRunoff"
netcdf_short_name[pcrglobwb_variable_name] = "accumulated_land_surface_runoff"
netcdf_unit[pcrglobwb_variable_name] = "m3.s-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = (
    "direct_runoff + interflow + baseflow, but not including local runoff from water bodies."
)
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "accuBaseflow"
netcdf_short_name[pcrglobwb_variable_name] = "accumulated_land_surface_baseflow"
netcdf_unit[pcrglobwb_variable_name] = "m3.s-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "discharge"
netcdf_short_name[pcrglobwb_variable_name] = "discharge"
netcdf_unit[pcrglobwb_variable_name] = "m3.s-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "totalRunoff"
netcdf_short_name[pcrglobwb_variable_name] = "total_runoff"
netcdf_unit[pcrglobwb_variable_name] = "m.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m.year-1"
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = "Including local changes at water bodies."
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "local_water_body_flux"
netcdf_short_name[pcrglobwb_variable_name] = "local_water_body_flux"
netcdf_unit[pcrglobwb_variable_name] = "m.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m.year-1"
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "accuTotalRunoff"
netcdf_short_name[pcrglobwb_variable_name] = "accumulated_total_surface_runoff"
netcdf_unit[pcrglobwb_variable_name] = "m3.s-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = "Including runoff from water bodies."
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "accuDirectRunoff"
netcdf_short_name[pcrglobwb_variable_name] = "accumulated_direct_runoff"
netcdf_unit[pcrglobwb_variable_name] = "m3.s-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "accuInterflowTotal"
netcdf_short_name[pcrglobwb_variable_name] = "accumulated_interflow"
netcdf_unit[pcrglobwb_variable_name] = "m3.s-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "accuSurfaceWaterAbstraction"
netcdf_short_name[pcrglobwb_variable_name] = "accumulated_surface_water_abstraction"
netcdf_unit[pcrglobwb_variable_name] = "m3.s-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "accuWaterBodyActEvaporation"
netcdf_short_name[pcrglobwb_variable_name] = "accumulated_water_body_actual_evaporation"
netcdf_unit[pcrglobwb_variable_name] = "m3.s-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "accuNonIrrReturnFlow"
netcdf_short_name[pcrglobwb_variable_name] = (
    "accumulated_return_flow_from_non_irrigation_demand_withdrawal"
)
netcdf_unit[pcrglobwb_variable_name] = "m3.s-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "accuSurfaceWaterInf"
netcdf_short_name[pcrglobwb_variable_name] = "accumulated_surface_water_infiltration"
netcdf_unit[pcrglobwb_variable_name] = "m3.s-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "accuNetGroundwaterDischarge"
netcdf_short_name[pcrglobwb_variable_name] = "accumulated_net_groundwater_discharge"
netcdf_unit[pcrglobwb_variable_name] = "m3.s-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = "baseflow - surface_water_infiltration."
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "accuStorGroundwaterTotalVolume"
netcdf_short_name[pcrglobwb_variable_name] = (
    "accumulated_total_groundwater_storage_volume"
)
netcdf_unit[pcrglobwb_variable_name] = "m3"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = "Non fossil and fossil groundwater storage."
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "net_liquid_water_to_soil"
netcdf_short_name[pcrglobwb_variable_name] = "net_liquid_water_to_soil"
netcdf_unit[pcrglobwb_variable_name] = "m.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m.year-1"
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "totalActiveStorageThickness"
netcdf_short_name[pcrglobwb_variable_name] = "total_thickness_of_active_water_storage"
netcdf_unit[pcrglobwb_variable_name] = "m"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = "Not including fossil groundwater."
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "totalWaterStorageThickness"
netcdf_short_name[pcrglobwb_variable_name] = "total_thickness_of_water_storage"
netcdf_unit[pcrglobwb_variable_name] = "m"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = "Including fossil groundwater."
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "totalWaterStorageVolume"
netcdf_short_name[pcrglobwb_variable_name] = "total_volume_of_water_storage"
netcdf_unit[pcrglobwb_variable_name] = "m3"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = "Including fossil groundwater."
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "surfaceWaterStorage"
netcdf_short_name[pcrglobwb_variable_name] = "surface_water_storage"
netcdf_unit[pcrglobwb_variable_name] = "m"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = (
    "Negative values may be reported, due to excessive demands."
)
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "waterBodyStorage"
netcdf_short_name[pcrglobwb_variable_name] = "lake_and_reservoir_storage"
netcdf_unit[pcrglobwb_variable_name] = "m3"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = (
    "The values given are for every lake and reservoir ids (not per cells) and after lake/reservoir releases/outflows."
)
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "channelStorage"
netcdf_short_name[pcrglobwb_variable_name] = "channel_storage"
netcdf_unit[pcrglobwb_variable_name] = "m3"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "snowMelt"
netcdf_short_name[pcrglobwb_variable_name] = "snow_melt"
netcdf_unit[pcrglobwb_variable_name] = "m.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m.year-1"
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "satDegUppSurface"
netcdf_short_name[pcrglobwb_variable_name] = "near_surface_soil_saturation_degree"
netcdf_unit[pcrglobwb_variable_name] = "1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = (
    "This variable can only be reported if 3 layer soil model is used."
)
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "storUppSurface"
netcdf_short_name[pcrglobwb_variable_name] = "near_surface_soil_storage"
netcdf_unit[pcrglobwb_variable_name] = "m"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
# upper 5 cm of soil
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = (
    "This variable can only be reported if 3 layer soil model is used."
)
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "nonIrrWaterConsumption"
netcdf_short_name[pcrglobwb_variable_name] = (
    "consumptive_water_use_for_non_irrigation_demand"
)
netcdf_unit[pcrglobwb_variable_name] = "m.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m.year-1"
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "nonIrrReturnFlow"
netcdf_short_name[pcrglobwb_variable_name] = (
    "return_flow_from_non_irrigation_demand_withdrawal"
)
netcdf_unit[pcrglobwb_variable_name] = "m.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m.year-1"
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "domesticReturnFlow"
netcdf_short_name[pcrglobwb_variable_name] = (
    "return_flow_from_domestic_water_withdrawal"
)
netcdf_unit[pcrglobwb_variable_name] = "m.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m.year-1"
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "livestockReturnFlow"
netcdf_short_name[pcrglobwb_variable_name] = (
    "return_flow_from_livestock_water_withdrawal"
)
netcdf_unit[pcrglobwb_variable_name] = "m.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m.year-1"
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "industryReturnFlow"
netcdf_short_name[pcrglobwb_variable_name] = (
    "return_flow_from_industry_water_withdrawal"
)
netcdf_unit[pcrglobwb_variable_name] = "m.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m.year-1"
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "manufactureReturnFlow"
netcdf_short_name[pcrglobwb_variable_name] = (
    "return_flow_from_manufacture_water_withdrawal"
)
netcdf_unit[pcrglobwb_variable_name] = "m.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m.year-1"
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "thermoelectricReturnFlow"
netcdf_short_name[pcrglobwb_variable_name] = (
    "return_flow_from_thermoelectric_water_withdrawal"
)
netcdf_unit[pcrglobwb_variable_name] = "m.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m.year-1"
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "land_surface_water_balance"
netcdf_short_name[pcrglobwb_variable_name] = "land_surface_water_balance"
netcdf_unit[pcrglobwb_variable_name] = "m.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m.year-1"
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = "Excluding surface water bodies."
latex_symbol[pcrglobwb_variable_name] = None

# fraction of surface water
pcrglobwb_variable_name = "dynamicFracWat"
netcdf_short_name[pcrglobwb_variable_name] = "fraction_of_surface_water"
netcdf_unit[pcrglobwb_variable_name] = "1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = "Fraction of surface water over the cell area."
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "groundwaterAbsReturnFlow"
netcdf_short_name[pcrglobwb_variable_name] = "return_flow_from_groundwater_abstraction"
netcdf_unit[pcrglobwb_variable_name] = "m.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m.year-1"
netcdf_long_name[pcrglobwb_variable_name] = "return_flow_from_groundwater_abstraction"
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "surfaceWaterInf"
netcdf_short_name[pcrglobwb_variable_name] = "surface_water_infiltration"
netcdf_unit[pcrglobwb_variable_name] = "m.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m.year-1"
netcdf_long_name[pcrglobwb_variable_name] = "surface_water_infiltration_to_groundwater"
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "netGroundwaterDischarge"
netcdf_short_name[pcrglobwb_variable_name] = "net_groundwater_discharge"
netcdf_unit[pcrglobwb_variable_name] = "m.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m.year-1"
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = (
    "baseflow - surface_water_infiltration. Values can be negative."
)
latex_symbol[pcrglobwb_variable_name] = None


pcrglobwb_variable_name = "surfaceWaterLevel"
netcdf_short_name[pcrglobwb_variable_name] = "surface_water_level"
netcdf_unit[pcrglobwb_variable_name] = "m"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = (
    "Estimate of surface/river water levels within surface water bodies (above channel bottom elevations)."
)
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "irrPaddyWaterWithdrawal"
netcdf_short_name[pcrglobwb_variable_name] = "paddy_irrigation_withdrawal"
netcdf_unit[pcrglobwb_variable_name] = "m.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m.year-1"
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = "Flux values given are over the entire cell area."
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "irrNonPaddyWaterWithdrawal"
netcdf_short_name[pcrglobwb_variable_name] = "non_paddy_irrigation_withdrawal"
netcdf_unit[pcrglobwb_variable_name] = "m.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m.year-1"
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = "Flux values given are over the entire cell area."
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "irrigationWaterWithdrawal"
netcdf_short_name[pcrglobwb_variable_name] = "irrigation_withdrawal"
netcdf_unit[pcrglobwb_variable_name] = "m.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m.year-1"
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = "Flux values given are over the entire cell area."
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "domesticWaterWithdrawal"
netcdf_short_name[pcrglobwb_variable_name] = "domestic_water_withdrawal"
netcdf_unit[pcrglobwb_variable_name] = "m.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m.year-1"
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = "Flux values given are over the entire cell area."
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "industryWaterWithdrawal"
netcdf_short_name[pcrglobwb_variable_name] = "industry_water_withdrawal"
netcdf_unit[pcrglobwb_variable_name] = "m.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m.year-1"
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = "Flux values given are over the entire cell area."
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "livestockWaterWithdrawal"
netcdf_short_name[pcrglobwb_variable_name] = "livestock_water_withdrawal"
netcdf_unit[pcrglobwb_variable_name] = "m.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m.year-1"
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = "Flux values given are over the entire cell area."
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "manufactureWaterWithdrawal"
netcdf_short_name[pcrglobwb_variable_name] = "manufacture_water_withdrawal"
netcdf_unit[pcrglobwb_variable_name] = "m.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m.year-1"
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = "Flux values given are over the entire cell area."
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "thermoelectricWaterWithdrawal"
netcdf_short_name[pcrglobwb_variable_name] = "thermoelectric_water_withdrawal"
netcdf_unit[pcrglobwb_variable_name] = "m.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m.year-1"
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = "Flux values given are over the entire cell area."
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "domesticWaterWithdrawalVolume"
netcdf_short_name[pcrglobwb_variable_name] = pcrglobwb_variable_name
netcdf_unit[pcrglobwb_variable_name] = "m3.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m3.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m3.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m3.year-1"
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "industryWaterWithdrawalVolume"
netcdf_short_name[pcrglobwb_variable_name] = pcrglobwb_variable_name
netcdf_unit[pcrglobwb_variable_name] = "m3.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m3.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m3.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m3.year-1"
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "livestockWaterWithdrawalVolume"
netcdf_short_name[pcrglobwb_variable_name] = pcrglobwb_variable_name
netcdf_unit[pcrglobwb_variable_name] = "m3.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m3.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m3.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m3.year-1"
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "irrigationWaterWithdrawalVolume"
netcdf_short_name[pcrglobwb_variable_name] = pcrglobwb_variable_name
netcdf_unit[pcrglobwb_variable_name] = "m3.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m3.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m3.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m3.year-1"
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "precipitation_at_irrigation"
netcdf_short_name[pcrglobwb_variable_name] = pcrglobwb_variable_name
netcdf_unit[pcrglobwb_variable_name] = "m.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m.year-1"
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = (
    "Flux values given are over the entire cell area (not only irrigation fraction)."
)
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "evaporation_from_irrigation"
netcdf_short_name[pcrglobwb_variable_name] = pcrglobwb_variable_name
netcdf_unit[pcrglobwb_variable_name] = "m.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m.year-1"
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = (
    "Flux values given are over the entire cell area (not only irrigation fraction)."
)
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "netLqWaterToSoil_at_irrigation"
netcdf_short_name[pcrglobwb_variable_name] = pcrglobwb_variable_name
netcdf_unit[pcrglobwb_variable_name] = "m.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m.year-1"
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = (
    "Flux values given are over the entire cell area (not only irrigation fraction)."
)
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "transpiration_from_irrigation"
netcdf_short_name[pcrglobwb_variable_name] = pcrglobwb_variable_name
netcdf_unit[pcrglobwb_variable_name] = "m.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m.year-1"
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = (
    "Flux values given are over the entire cell area (not only irrigation fraction)."
)
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "irrigation_direct_loss_irrigation"
netcdf_short_name[pcrglobwb_variable_name] = pcrglobwb_variable_name
netcdf_unit[pcrglobwb_variable_name] = "m.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m.year-1"
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = (
    "Flux values given are over the entire cell area (not only irrigation fraction)."
)
latex_symbol[pcrglobwb_variable_name] = None

for irrigation_type in ["irrPaddy", "irrNonPaddy"]:
    for flux in [
        "precipitation_at",
        "evaporation_from",
        "netLqWaterToSoil_at",
        "transpiration_from",
        "irrigation_direct_loss",
    ]:
        pcrglobwb_variable_name = f"{flux}_{irrigation_type}"
        netcdf_short_name[pcrglobwb_variable_name] = pcrglobwb_variable_name
        netcdf_unit[pcrglobwb_variable_name] = "m.day-1"
        netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m.week-1"
        netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m.month-1"
        netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m.year-1"
        netcdf_long_name[pcrglobwb_variable_name] = None
        description[pcrglobwb_variable_name] = None
        comment[pcrglobwb_variable_name] = (
            f"Flux values given are over the entire cell area (not only the {irrigation_type} fraction)."
        )
        latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "precipitation_at_irrigation_volume"
netcdf_short_name[pcrglobwb_variable_name] = pcrglobwb_variable_name
netcdf_unit[pcrglobwb_variable_name] = "m3.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m3.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m3.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m3.year-1"
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "evaporation_from_irrigation_volume"
netcdf_short_name[pcrglobwb_variable_name] = pcrglobwb_variable_name
netcdf_unit[pcrglobwb_variable_name] = "m3.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m3.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m3.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m3.year-1"
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "netLqWaterToSoil_at_irrigation_volume"
netcdf_short_name[pcrglobwb_variable_name] = pcrglobwb_variable_name
netcdf_unit[pcrglobwb_variable_name] = "m3.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m3.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m3.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m3.year-1"
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "transpiration_from_irrigation_volume"
netcdf_short_name[pcrglobwb_variable_name] = pcrglobwb_variable_name
netcdf_unit[pcrglobwb_variable_name] = "m3.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m3.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m3.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m3.year-1"
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "lake_and_reservoir_inflow"
netcdf_short_name[pcrglobwb_variable_name] = pcrglobwb_variable_name
netcdf_unit[pcrglobwb_variable_name] = "m3.s"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None


pcrglobwb_variable_name = "groundwaterVolumeEstimate"
netcdf_short_name[pcrglobwb_variable_name] = "groundwater_volume_estimate"
netcdf_unit[pcrglobwb_variable_name] = "m3"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = (
    "Note that the calculated values are until a certain aquifer/layer bottom elevation. Please check the assumption. Values can be negative."
)
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "groundwaterThicknessEstimate"
netcdf_short_name[pcrglobwb_variable_name] = "groundwater_thickness_estimate"
netcdf_unit[pcrglobwb_variable_name] = "m"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = (
    "Note that the calculated values are until a certain aquifer/layer bottom elevation. Please check the assumption. Values can be negative."
)
latex_symbol[pcrglobwb_variable_name] = None

# added by Joren
pcrglobwb_variable_name = "transportVolSnow"
netcdf_short_name[pcrglobwb_variable_name] = "transportVolSnow"
netcdf_unit[pcrglobwb_variable_name] = "m^3/day"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m3.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m3.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m3.year-1"
netcdf_standard_name[pcrglobwb_variable_name] = "transportVolSnow"
netcdf_long_name[pcrglobwb_variable_name] = "Transport Snow Water Equivalent"
description[pcrglobwb_variable_name] = (
    "Transport of total water mass of the snowpack (frozen), averaged over a grid cell"
)
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "incomingVolSnow"
netcdf_short_name[pcrglobwb_variable_name] = "incomingVolSnow"
netcdf_unit[pcrglobwb_variable_name] = "m^3/day"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m3.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m3.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m3.year-1"
netcdf_standard_name[pcrglobwb_variable_name] = "incomingVolSnow"
netcdf_long_name[pcrglobwb_variable_name] = "Incoming Snow Water Equivalent"
description[pcrglobwb_variable_name] = (
    "Incoming of total water mass of the snowpack (frozen), averaged over a grid cell"
)
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "transportFreeWater"
netcdf_short_name[pcrglobwb_variable_name] = "transportFreeWater"
netcdf_unit[pcrglobwb_variable_name] = "m^3/day"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m3.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m3.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m3.year-1"
netcdf_standard_name[pcrglobwb_variable_name] = "transportFreeWater"
netcdf_long_name[pcrglobwb_variable_name] = "Transport of Water in Snow Pack"
description[pcrglobwb_variable_name] = (
    "Transport of total water mass of the snowpack (liquid), averaged over a grid cell"
)
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "incomingFreeWater"
netcdf_short_name[pcrglobwb_variable_name] = "incomingFreeWater"
netcdf_unit[pcrglobwb_variable_name] = "m^3/day"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "m3.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "m3.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "m3.year-1"
netcdf_standard_name[pcrglobwb_variable_name] = "incomingFreeWater"
netcdf_long_name[pcrglobwb_variable_name] = "Incoming Water in Snow Pack"
description[pcrglobwb_variable_name] = (
    "Incoming of total water mass in the snowpack (liquid), averaged over a grid cell"
)
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None


# DynQual

# water temperature
pcrglobwb_variable_name = "waterTemp"
netcdf_short_name[pcrglobwb_variable_name] = "waterTemperature"
netcdf_unit[pcrglobwb_variable_name] = "K"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = "Temperature_of_surface_water"
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = (
    "Surface water temperature assuming fully mixed conditions"
)
latex_symbol[pcrglobwb_variable_name] = None

# ice thickness
pcrglobwb_variable_name = "iceThickness"
netcdf_short_name[pcrglobwb_variable_name] = "iceThickness"
netcdf_unit[pcrglobwb_variable_name] = "m"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = "Thickness_of_ice_layer"
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = "Thickness of ice layer on channel network"
latex_symbol[pcrglobwb_variable_name] = None

# minimum power plant demands for temperature-dependent technologies
pcrglobwb_variable_name = "powerplants_fw_qmin"
netcdf_short_name[pcrglobwb_variable_name] = "powerplants_fw_qmin"
netcdf_unit[pcrglobwb_variable_name] = "m3.s-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = "minimum_freshwater_demands_powerplants"
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = (
    "powerplants minimum demands in m3 s-1 (temperature-dependent technologies)"
)
latex_symbol[pcrglobwb_variable_name] = None

# power plant demands for temperature-dependent technologies
pcrglobwb_variable_name = "powerplants_fw_q"
netcdf_short_name[pcrglobwb_variable_name] = "powerplants_fw_q"
netcdf_unit[pcrglobwb_variable_name] = "m3.s-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = "freshwater_demands_powerplants"
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = (
    "powerplants demands in m3 s-1 (temperature-dependent technologies)"
)
latex_symbol[pcrglobwb_variable_name] = None

# unrouted water temperature loads from power plants
pcrglobwb_variable_name = "PowTwload"
netcdf_short_name[pcrglobwb_variable_name] = "PowTwload"
netcdf_unit[pcrglobwb_variable_name] = "W"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = "unrouted_temperature_loadings"
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = (
    "heat dumps from thermoelectric powerplants (for temperature pollution)"
)
latex_symbol[pcrglobwb_variable_name] = None

# unrouted total dissolved solids (TDS) loads
pcrglobwb_variable_name = "TDSload"
netcdf_short_name[pcrglobwb_variable_name] = "TDSload"
netcdf_unit[pcrglobwb_variable_name] = "g.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "g.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "g.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "g.year-1"
netcdf_long_name[pcrglobwb_variable_name] = "unrouted_TDS_loadings"
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = "unrouted TDS loadings (for salinity pollution)"
latex_symbol[pcrglobwb_variable_name] = None

# unrouted domestic TDS loads
pcrglobwb_variable_name = "Dom_TDSload"
netcdf_short_name[pcrglobwb_variable_name] = "DomTDSload"
netcdf_unit[pcrglobwb_variable_name] = "g.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "g.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "g.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "g.year-1"
netcdf_long_name[pcrglobwb_variable_name] = "unrouted_DomTDS_loadings"
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = (
    "unrouted Domestic TDS loadings (for salinity pollution)"
)
latex_symbol[pcrglobwb_variable_name] = None

# unrouted manufacturing TDS loads
pcrglobwb_variable_name = "Man_TDSload"
netcdf_short_name[pcrglobwb_variable_name] = "ManTDSload"
netcdf_unit[pcrglobwb_variable_name] = "g.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "g.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "g.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "g.year-1"
netcdf_long_name[pcrglobwb_variable_name] = "unrouted_ManTDS_loadings"
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = (
    "unrouted Manufacturing TDS loadings (for salinity pollution)"
)
latex_symbol[pcrglobwb_variable_name] = None

# unrouted urban surface runoff TDS loads
pcrglobwb_variable_name = "USR_TDSload"
netcdf_short_name[pcrglobwb_variable_name] = "USRTDSload"
netcdf_unit[pcrglobwb_variable_name] = "g.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "g.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "g.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "g.year-1"
netcdf_long_name[pcrglobwb_variable_name] = "unrouted_USRTDS_loadings"
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = (
    "unrouted Urban Surface Runoff TDS loadings (for salinity pollution)"
)
latex_symbol[pcrglobwb_variable_name] = None

# unrouted irrigation TDS loads
pcrglobwb_variable_name = "Irr_TDSload"
netcdf_short_name[pcrglobwb_variable_name] = "IrrTDSload"
netcdf_unit[pcrglobwb_variable_name] = "g.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "g.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "g.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "g.year-1"
netcdf_long_name[pcrglobwb_variable_name] = "unrouted_IrrTDS_loadings"
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = (
    "unrouted irrigation TDS loadings (for salinity pollution)"
)
latex_symbol[pcrglobwb_variable_name] = None

# unrouted biochemical oxygen demand (BOD) loads
pcrglobwb_variable_name = "BODload"
netcdf_short_name[pcrglobwb_variable_name] = "BODload"
netcdf_unit[pcrglobwb_variable_name] = "g.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "g.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "g.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "g.year-1"
netcdf_long_name[pcrglobwb_variable_name] = "unrouted_BOD_loadings"
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = "unrouted BOD loadings (for organic pollution)"
latex_symbol[pcrglobwb_variable_name] = None

# unrouted domestic BOD loads
pcrglobwb_variable_name = "Dom_BODload"
netcdf_short_name[pcrglobwb_variable_name] = "DomBODload"
netcdf_unit[pcrglobwb_variable_name] = "g.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "g.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "g.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "g.year-1"
netcdf_long_name[pcrglobwb_variable_name] = "unrouted_DomBOD_loadings"
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = (
    "unrouted Domestic BOD loadings (for organic pollution)"
)
latex_symbol[pcrglobwb_variable_name] = None

# unrouted manufacturing BOD loads
pcrglobwb_variable_name = "Man_BODload"
netcdf_short_name[pcrglobwb_variable_name] = "ManBODload"
netcdf_unit[pcrglobwb_variable_name] = "g.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "g.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "g.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "g.year-1"
netcdf_long_name[pcrglobwb_variable_name] = "unrouted_ManBOD_loadings"
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = (
    "unrouted Manufacturing BOD loadings (for organic pollution)"
)
latex_symbol[pcrglobwb_variable_name] = None

# unrouted urban surface runoff BOD loads
pcrglobwb_variable_name = "USR_BODload"
netcdf_short_name[pcrglobwb_variable_name] = "USRBODload"
netcdf_unit[pcrglobwb_variable_name] = "g.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "g.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "g.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "g.year-1"
netcdf_long_name[pcrglobwb_variable_name] = "unrouted_USRBOD_loadings"
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = (
    "unrouted Urban Surface Runoff BOD loadings (for organic pollution)"
)
latex_symbol[pcrglobwb_variable_name] = None

# unrouted intensive livestock BOD loads
pcrglobwb_variable_name = "intLiv_BODload"
netcdf_short_name[pcrglobwb_variable_name] = "intLivBODload"
netcdf_unit[pcrglobwb_variable_name] = "g.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "g.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "g.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "g.year-1"
netcdf_long_name[pcrglobwb_variable_name] = "unrouted_intLivBOD_loadings"
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = (
    "unrouted Intensive Livestock BOD loadings (for organic pollution)"
)
latex_symbol[pcrglobwb_variable_name] = None

# unrouted extensive livestock BOD loads
pcrglobwb_variable_name = "extLiv_BODload"
netcdf_short_name[pcrglobwb_variable_name] = "extLivBODload"
netcdf_unit[pcrglobwb_variable_name] = "g.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "g.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "g.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "g.year-1"
netcdf_long_name[pcrglobwb_variable_name] = "unrouted_extLivBOD_loadings"
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = (
    "unrouted Extensive Livestock BOD loadings (for organic pollution)"
)
latex_symbol[pcrglobwb_variable_name] = None

# unrouted fecal coliform (FC) loads
pcrglobwb_variable_name = "FCload"
netcdf_short_name[pcrglobwb_variable_name] = "FCload"
netcdf_unit[pcrglobwb_variable_name] = "million_cfu.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "million_cfu.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "million_cfu.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "million_cfu.year-1"
netcdf_long_name[pcrglobwb_variable_name] = "unrouted_FC_loadings"
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = "unrouted FC loadings (for pathogen pollution)"
latex_symbol[pcrglobwb_variable_name] = None

# unrouted domestic FC loads
pcrglobwb_variable_name = "Dom_FCload"
netcdf_short_name[pcrglobwb_variable_name] = "DomFCload"
netcdf_unit[pcrglobwb_variable_name] = "million_cfu.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "million_cfu.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "million_cfu.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "million_cfu.year-1"
netcdf_long_name[pcrglobwb_variable_name] = "unrouted_DomFC_loadings"
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = (
    "unrouted Domestic FC loadings (for pathogen pollution)"
)
latex_symbol[pcrglobwb_variable_name] = None

# unrouted manufacturing FC loads
pcrglobwb_variable_name = "Man_FCload"
netcdf_short_name[pcrglobwb_variable_name] = "ManFCload"
netcdf_unit[pcrglobwb_variable_name] = "million_cfu.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "million_cfu.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "million_cfu.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "million_cfu.year-1"
netcdf_long_name[pcrglobwb_variable_name] = "unrouted_ManFC_loadings"
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = (
    "unrouted Manufacturing FC loadings (for pathogen pollution)"
)
latex_symbol[pcrglobwb_variable_name] = None

# unrouted urban surface runoff FC loads
pcrglobwb_variable_name = "USR_FCload"
netcdf_short_name[pcrglobwb_variable_name] = "USRFCload"
netcdf_unit[pcrglobwb_variable_name] = "million_cfu.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "million_cfu.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "million_cfu.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "million_cfu.year-1"
netcdf_long_name[pcrglobwb_variable_name] = "unrouted_USRFC_loadings"
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = (
    "unrouted Urban Surface Runoff FC loadings (for pathogen pollution)"
)
latex_symbol[pcrglobwb_variable_name] = None

# unrouted intensive livestock FC loads
pcrglobwb_variable_name = "intLiv_FCload"
netcdf_short_name[pcrglobwb_variable_name] = "intLivFCload"
netcdf_unit[pcrglobwb_variable_name] = "million_cfu.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "million_cfu.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "million_cfu.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "million_cfu.year-1"
netcdf_long_name[pcrglobwb_variable_name] = "unrouted_intLivFC_loadings"
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = (
    "unrouted Intensive Livestock FC loadings (for pathogen pollution)"
)
latex_symbol[pcrglobwb_variable_name] = None

# unrouted extensive livestock FC loads
pcrglobwb_variable_name = "extLiv_FCload"
netcdf_short_name[pcrglobwb_variable_name] = "extLivFCload"
netcdf_unit[pcrglobwb_variable_name] = "million_cfu.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = "million_cfu.week-1"
netcdf_monthly_total_unit[pcrglobwb_variable_name] = "million_cfu.month-1"
netcdf_yearly_total_unit[pcrglobwb_variable_name] = "million_cfu.year-1"
netcdf_long_name[pcrglobwb_variable_name] = "unrouted_extLivFC_loadings"
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = (
    "unrouted Extensive Livestock FC loadings (for pathogen pollution)"
)
latex_symbol[pcrglobwb_variable_name] = None

# routed TDS loads
pcrglobwb_variable_name = "routedTDS"
netcdf_short_name[pcrglobwb_variable_name] = "routedTDS"
netcdf_unit[pcrglobwb_variable_name] = "g"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = "routed_TDS_loadings"
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = "TDS loadings routed through surface water network"
latex_symbol[pcrglobwb_variable_name] = None

# in-stream TDS loadings (flux)
pcrglobwb_variable_name = "TDSflux"
netcdf_short_name[pcrglobwb_variable_name] = "TDSflux"
netcdf_unit[pcrglobwb_variable_name] = "g s-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = "instream_TDS_flux"
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = (
    "TDS loadings routed through surface water network per unit time"
)
latex_symbol[pcrglobwb_variable_name] = None

# routed domestic TDS loads
pcrglobwb_variable_name = "routedDomTDS"
netcdf_short_name[pcrglobwb_variable_name] = "routedDomTDS"
netcdf_unit[pcrglobwb_variable_name] = "g"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = "routed_DomTDS_loadings"
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = (
    "Domestic TDS loadings routed through surface water network"
)
latex_symbol[pcrglobwb_variable_name] = None

# routed manufacturing TDS loads
pcrglobwb_variable_name = "routedManTDS"
netcdf_short_name[pcrglobwb_variable_name] = "routedManTDS"
netcdf_unit[pcrglobwb_variable_name] = "g"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = "routed_ManTDS_loadings"
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = (
    "Manufacturing TDS loadings routed through surface water network"
)
latex_symbol[pcrglobwb_variable_name] = None

# routed urban surface runoff TDS loads
pcrglobwb_variable_name = "routedUSRTDS"
netcdf_short_name[pcrglobwb_variable_name] = "routedUSRTDS"
netcdf_unit[pcrglobwb_variable_name] = "g"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = "routed_USRTDS_loadings"
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = (
    "Urban Surface Runoff TDS loadings routed through surface water network"
)
latex_symbol[pcrglobwb_variable_name] = None

# routed irrigation TDS loads
pcrglobwb_variable_name = "routedIrrTDS"
netcdf_short_name[pcrglobwb_variable_name] = "routedIrrTDS"
netcdf_unit[pcrglobwb_variable_name] = "g"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = "routed_IrrTDS_loadings"
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = (
    "Irrigation TDS loadings routed through surface water network"
)
latex_symbol[pcrglobwb_variable_name] = None

# routed BOD loads
pcrglobwb_variable_name = "routedBOD"
netcdf_short_name[pcrglobwb_variable_name] = "routedBOD"
netcdf_unit[pcrglobwb_variable_name] = "g"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = "routed_BOD_loadings"
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = "BOD loadings routed through surface water network"
latex_symbol[pcrglobwb_variable_name] = None

# in-stream BOD loadings (flux)
pcrglobwb_variable_name = "BODflux"
netcdf_short_name[pcrglobwb_variable_name] = "BODflux"
netcdf_unit[pcrglobwb_variable_name] = "g s-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = "instream_BOD_flux"
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = (
    "BOD loadings routed through surface water network per unit time"
)
latex_symbol[pcrglobwb_variable_name] = None

# routed domestic BOD loads
pcrglobwb_variable_name = "routedDomBOD"
netcdf_short_name[pcrglobwb_variable_name] = "routedDomBOD"
netcdf_unit[pcrglobwb_variable_name] = "g"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = "routed_DomBOD_loadings"
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = (
    "Domestic BOD loadings routed through surface water network"
)
latex_symbol[pcrglobwb_variable_name] = None

# routed manufacturing BOD loads
pcrglobwb_variable_name = "routedManBOD"
netcdf_short_name[pcrglobwb_variable_name] = "routedManBOD"
netcdf_unit[pcrglobwb_variable_name] = "g"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = "routed_ManBOD_loadings"
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = (
    "Manufacturing BOD loadings routed through surface water network"
)
latex_symbol[pcrglobwb_variable_name] = None

# routed urban surface runoff BOD loads
pcrglobwb_variable_name = "routedUSRBOD"
netcdf_short_name[pcrglobwb_variable_name] = "routedUSRBOD"
netcdf_unit[pcrglobwb_variable_name] = "g"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = "routed_USRBOD_loadings"
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = (
    "Urban Surface Runoff BOD loadings routed through surface water network"
)
latex_symbol[pcrglobwb_variable_name] = None

# routed intensive livestock BOD loads
pcrglobwb_variable_name = "routedintLivBOD"
netcdf_short_name[pcrglobwb_variable_name] = "routedintLivBOD"
netcdf_unit[pcrglobwb_variable_name] = "g"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = "routed_intLivBOD_loadings"
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = (
    "Intensive Livestock BOD loadings routed through surface water network"
)
latex_symbol[pcrglobwb_variable_name] = None

# routed extensive livestock BOD loads
pcrglobwb_variable_name = "routedextLivBOD"
netcdf_short_name[pcrglobwb_variable_name] = "routedextLivBOD"
netcdf_unit[pcrglobwb_variable_name] = "g"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = "routed_extLivBOD_loadings"
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = (
    "Extensive Livestock BOD loadings routed through surface water network"
)
latex_symbol[pcrglobwb_variable_name] = None

# routed FC loads
pcrglobwb_variable_name = "routedFC"
netcdf_short_name[pcrglobwb_variable_name] = "routedFC"
netcdf_unit[pcrglobwb_variable_name] = "million_cfu"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = "routed_FC_loadings"
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = "FC loadings routed through surface water network"
latex_symbol[pcrglobwb_variable_name] = None

# in-stream FC loadings (flux)
pcrglobwb_variable_name = "FCflux"
netcdf_short_name[pcrglobwb_variable_name] = "FCflux"
netcdf_unit[pcrglobwb_variable_name] = "million cfu s-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = "instream_TDS_flux"
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = (
    "FC loadings routed through surface water network per unit time"
)
latex_symbol[pcrglobwb_variable_name] = None

# routed domestic FC loads
pcrglobwb_variable_name = "routedDomFC"
netcdf_short_name[pcrglobwb_variable_name] = "routedDomFC"
netcdf_unit[pcrglobwb_variable_name] = "million_cfu"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = "routed_DomFC_loadings"
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = (
    "Domestic FC loadings routed through surface water network"
)
latex_symbol[pcrglobwb_variable_name] = None

# routed manufacturing FC loads
pcrglobwb_variable_name = "routedManFC"
netcdf_short_name[pcrglobwb_variable_name] = "routedManFC"
netcdf_unit[pcrglobwb_variable_name] = "million_cfu"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = "routed_ManFC_loadings"
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = (
    "Manufacturing FC loadings routed through surface water network"
)
latex_symbol[pcrglobwb_variable_name] = None

# routed urban surface runoff FC loads
pcrglobwb_variable_name = "routedUSRFC"
netcdf_short_name[pcrglobwb_variable_name] = "routedUSRFC"
netcdf_unit[pcrglobwb_variable_name] = "million_cfu"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = "routed_USRFC_loadings"
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = (
    "Urban Surface Runoff FC loadings routed through surface water network"
)
latex_symbol[pcrglobwb_variable_name] = None

# routed intensive livestock FC loads
pcrglobwb_variable_name = "routedintLivFC"
netcdf_short_name[pcrglobwb_variable_name] = "routedintLivFC"
netcdf_unit[pcrglobwb_variable_name] = "million_cfu"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = "routed_intLivFC_loadings"
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = (
    "Intensive Livestock FC loadings routed through surface water network"
)
latex_symbol[pcrglobwb_variable_name] = None

# routed extensive livestock FC loads
pcrglobwb_variable_name = "routedextLivFC"
netcdf_short_name[pcrglobwb_variable_name] = "routedextLivFC"
netcdf_unit[pcrglobwb_variable_name] = "million_cfu"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = "routed_extLivFC_loadings"
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = (
    "Extensive Livestock FC loadings routed through surface water network"
)
latex_symbol[pcrglobwb_variable_name] = None

# salinity pollution (TDS concentration, mg/L)
pcrglobwb_variable_name = "salinity"
netcdf_short_name[pcrglobwb_variable_name] = "salinity"
netcdf_unit[pcrglobwb_variable_name] = "mg.l"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = "salinity_concentration"
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = "In-stream salinity (TDS) concentration in mg.l"
latex_symbol[pcrglobwb_variable_name] = None

# organic pollution (BOD concentration, mg/L)
pcrglobwb_variable_name = "organic"
netcdf_short_name[pcrglobwb_variable_name] = "organic"
netcdf_unit[pcrglobwb_variable_name] = "mg.l"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = "organic_concentration"
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = "In-stream organic (BOD) concentration in mg.l"
latex_symbol[pcrglobwb_variable_name] = None

# dissolved oxygen (DO concentration, mg/L)
pcrglobwb_variable_name = "dissolved_oxygen"
netcdf_short_name[pcrglobwb_variable_name] = "dissolved_oxygen"
netcdf_unit[pcrglobwb_variable_name] = "mg.l"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = "dissolved_oxygen_concentration"
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = "In-stream DO concentration in mg.l"
latex_symbol[pcrglobwb_variable_name] = None

# pathogen pollution (FC concentration, cfu/100mL)
pcrglobwb_variable_name = "pathogen"
netcdf_short_name[pcrglobwb_variable_name] = "pathogen"
netcdf_unit[pcrglobwb_variable_name] = "cfu.100ml"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = "pathogen_concentration"
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = "In-stream pathogen (FC) concentration in cfu.100ml"
latex_symbol[pcrglobwb_variable_name] = None

# ======================================================================================
# STATIC MODEL PARAMETERS (outStaticNC): constant over time, written once at startup
# ======================================================================================

pcrglobwb_variable_name = "recessionCoeff"
netcdf_short_name[pcrglobwb_variable_name] = "groundwater_recession_coefficient"
netcdf_unit[pcrglobwb_variable_name] = "day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "specificYield"
netcdf_short_name[pcrglobwb_variable_name] = "aquifer_specific_yield"
netcdf_unit[pcrglobwb_variable_name] = "1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "kSatAquifer"
netcdf_short_name[pcrglobwb_variable_name] = "aquifer_saturated_hydraulic_conductivity"
netcdf_unit[pcrglobwb_variable_name] = "m.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "riverBedConductivity"
netcdf_short_name[pcrglobwb_variable_name] = "river_bed_hydraulic_conductivity"
netcdf_unit[pcrglobwb_variable_name] = "m.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "totalGroundwaterThickness"
netcdf_short_name[pcrglobwb_variable_name] = "total_groundwater_thickness"
netcdf_unit[pcrglobwb_variable_name] = "m"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "cellArea"
netcdf_short_name[pcrglobwb_variable_name] = "cell_area"
netcdf_unit[pcrglobwb_variable_name] = "m2"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "channelLength"
netcdf_short_name[pcrglobwb_variable_name] = "channel_length"
netcdf_unit[pcrglobwb_variable_name] = "m"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "gradient"
netcdf_short_name[pcrglobwb_variable_name] = "channel_gradient"
netcdf_unit[pcrglobwb_variable_name] = "m.m-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "manningsN"
netcdf_short_name[pcrglobwb_variable_name] = "channel_manning_coefficient"
netcdf_unit[pcrglobwb_variable_name] = "s.m-1/3"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "kSatUpp"
netcdf_short_name[pcrglobwb_variable_name] = (
    "upper_soil_saturated_hydraulic_conductivity"
)
netcdf_unit[pcrglobwb_variable_name] = "m.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "kSatLow"
netcdf_short_name[pcrglobwb_variable_name] = (
    "lower_soil_saturated_hydraulic_conductivity"
)
netcdf_unit[pcrglobwb_variable_name] = "m.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "storCapUpp"
netcdf_short_name[pcrglobwb_variable_name] = "upper_soil_storage_capacity"
netcdf_unit[pcrglobwb_variable_name] = "m"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "storCapLow"
netcdf_short_name[pcrglobwb_variable_name] = "lower_soil_storage_capacity"
netcdf_unit[pcrglobwb_variable_name] = "m"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "kSatUpp000005"
netcdf_short_name[pcrglobwb_variable_name] = (
    "soil_saturated_hydraulic_conductivity_0_5cm"
)
netcdf_unit[pcrglobwb_variable_name] = "m.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "kSatUpp005030"
netcdf_short_name[pcrglobwb_variable_name] = (
    "soil_saturated_hydraulic_conductivity_5_30cm"
)
netcdf_unit[pcrglobwb_variable_name] = "m.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "kSatLow030150"
netcdf_short_name[pcrglobwb_variable_name] = (
    "soil_saturated_hydraulic_conductivity_30_150cm"
)
netcdf_unit[pcrglobwb_variable_name] = "m.day-1"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "storCapUpp000005"
netcdf_short_name[pcrglobwb_variable_name] = "soil_storage_capacity_0_5cm"
netcdf_unit[pcrglobwb_variable_name] = "m"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "storCapUpp005030"
netcdf_short_name[pcrglobwb_variable_name] = "soil_storage_capacity_5_30cm"
netcdf_unit[pcrglobwb_variable_name] = "m"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "storCapLow030150"
netcdf_short_name[pcrglobwb_variable_name] = "soil_storage_capacity_30_150cm"
netcdf_unit[pcrglobwb_variable_name] = "m"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None

pcrglobwb_variable_name = "rootZoneWaterStorageCap"
netcdf_short_name[pcrglobwb_variable_name] = "root_zone_water_storage_capacity"
netcdf_unit[pcrglobwb_variable_name] = "m"
netcdf_weekly_total_unit[pcrglobwb_variable_name] = None
netcdf_monthly_total_unit[pcrglobwb_variable_name] = None
netcdf_yearly_total_unit[pcrglobwb_variable_name] = None
netcdf_long_name[pcrglobwb_variable_name] = None
description[pcrglobwb_variable_name] = None
comment[pcrglobwb_variable_name] = None
latex_symbol[pcrglobwb_variable_name] = None
