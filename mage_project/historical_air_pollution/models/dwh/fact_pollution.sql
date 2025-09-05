{{ config(
    materialized='incremental',
) }}
    
select
    dl.city_id,
    pr.dt,
    pr.aqi,
    pr.co,
    pr.nitro_oxide,
    pr.no2,
    pr.o3,
    pr.so2,
    pr.pm2_5,
    pr.pm10,
    pr.nh3
from datalake.refined.pollution_refined as pr
left join datalake.dwh.dim_location as dl
    on pr.lat = dl.lat and pr.lon = dl.lon
where pr.dt not in (select distinct dt from datalake.dwh.fact_pollution)
-- {% if is_incremental() %}
-- join latest on pr.dt > latest.max_dt
-- {% endif %}