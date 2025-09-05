{{ config(materialized='view') }}

with air_data as (
    select * from {{ ref('fact_pollution') }}
)
    select 
    -- Grouping 
    country as country,
    city_name as city,
    extract(year from from_unixtime(dt))  as year_time,
    extract(month from from_unixtime(dt)) as month_time,
    extract(day from from_unixtime(dt))   as day_time,

    -- Calculation 
    ROUND(AVG(co), 2) AS daily_CO,
    ROUND(AVG(nitro_oxide), 2) AS daily_NO,
    ROUND(AVG(no2), 2) AS daily_NO2,
    ROUND(AVG(o3), 2) AS daily_O3,
    ROUND(AVG(so2), 2) AS daily_SO2,
    ROUND(AVG(pm2_5), 2) AS daily_PM2_5,
    ROUND(AVG(pm10), 2) AS daily_PM10,
    ROUND(AVG(nh3), 2) AS daily_NH3

    
    from air_data ad
    left join datalake.dwh.dim_location dl on ad.city_id = dl.city_id
    group by 1,2,3,4,5