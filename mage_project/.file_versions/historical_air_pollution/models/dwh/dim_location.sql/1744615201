{{ config(materialized='incremental') }}

select distinct
    city_id ,
    name as city_name ,
    country ,
    timezone ,
    coord_lon as lon ,
    coord_lat as lat ,
    population 
from datalake.refined.weather_refined
where city_id > (select COALESCE(max(city_id),0) from datalake.dwh.dim_location)
-- {% if is_incremental() %}
-- where city_id > (select COALESCE(max(city_id),0) from datalake.dwh.dim_location)
-- {% endif %}
