{{ config(materialized='table') }}


select 
    *,
    {{ get_aqi_description('daily_aqi') }} as daily_aqi_description
from {{ ref('daily_aqi_cal') }}
