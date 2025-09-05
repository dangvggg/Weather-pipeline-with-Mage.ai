{{ config(materialized='incremental') }}
select
weather_id ,
city_id ,
sunrise ,
sunset ,
visibility ,
dt ,
temperature ,
feels_like ,
temp_min ,
temp_max ,
pressure ,
humidity ,
wind_speed ,
wind_deg ,
wind_gust ,
cloud_all ,
rain_3h
from datalake.refined.weather_refined
where dt not in (select distinct dt from datalake.dwh.fact_weather)
-- {% if is_incremental() %}
-- where dt > (select max(dt) from {{ this }})
-- {% endif %}