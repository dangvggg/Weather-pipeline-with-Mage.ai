{{ config(materialized='incremental') }}


select 
    cast(lon as double)  as lon,
    cast(lat as double)  as lat,
    cast(dt as integer)   as dt,
    cast(aqi as integer)  as aqi,
    cast(co as double)  as co,
    cast(nitro_oxide as double)   as nitro_oxide,
    cast(no2 as double)  as no2,
    cast(o3 as double)   as o3,
    cast(so2 as double)  as so2,
    cast(pm2_5 as double)  as pm2_5,
    cast(pm10 as double)  as pm10,
    cast(nh3 as double)  as nh3,
    cast(partition_date as date)   as partition_date
from datalake.raw.pollution_raw 
where dt not in (select distinct dt from datalake.refined.pollution_refined)