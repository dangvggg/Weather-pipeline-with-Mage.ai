{{ config(materialized='incremental') }}

select distinct
    weather_id,
    main,
    description,
    icon
from datalake.refined.weather_refined
where weather_id not in (select weather_id from datalake.dwh.dim_weather_status)
-- {% if is_incremental() %}
-- where weather_id > (select max(weather_id) from {{ this }})
-- {% endif %}
