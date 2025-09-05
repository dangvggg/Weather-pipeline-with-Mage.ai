{{ config(materialized='view') }}

with air_data as (
    select * from {{ ref('fact_weather') }}
)

select 
    -- Grouping 
    country as country,
    city_name as city,
    date_format(from_unixtime(dt), '%Y-%m-%d %H:00:00') AS date_time,
    extract(year from from_unixtime(dt))  as year_time,
    extract(month from from_unixtime(dt)) as month_time,
    extract(day from from_unixtime(dt))   as day_time,
    extract(hour from from_unixtime(dt))  as hour_time,

    -- Calculation 
    "visibility" as "visibility",
    temperature as temperature,
    feels_like as feels_like_temp,
    temp_min as temp_min,
    temp_max as temp_max,
    pressure as pressure,
    humidity as humidity,
    cloud_all as cloud_all,
    wind_speed as wind_speed,
    wind_deg as wind_deg,
    wind_gust as wind_gust,
    rain_3h as rain_3h,
    main as main,
    description as description

from air_data ad
left join datalake.dwh.dim_location dl on ad.city_id = dl.city_id
left join datalake.dwh.dim_weather_status dws on ad.weather_id = dws.weather_id  

