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
    extract(hour from from_unixtime(dt))   as hour_time, 

    -- Calculation 
    avg(co) as hourly_CO,
    avg(nitro_oxide) as hourly_NO,
    avg(no2) as hourly_NO2,
    avg(o3) as hourly_O3,
    avg(so2) as hourly_SO2,
    avg(pm2_5) as hourly_PM2_5,
    avg(pm10) as hourly_PM10,
    avg(nh3) as hourly_NH3
    
    from air_data ad
    left join datalake.dwh.dim_location dl on ad.city_id = dl.city_id
    group by 1,2,3,4,5,6