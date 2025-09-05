{{ config(materialized='incremental') }}

select 
  cast(dt as integer) as dt,
  cast(visibility as integer) as visibility,
  cast(pop as integer) as pop,
  cast(dt_txt as varchar) as dt_txt,
  cast(main_temp as double) as temperature,
  cast(feels_like as double) as feels_like,
  cast(temp_min as double) as temp_min,
  cast(temp_max as double) as temp_max,
  cast(pressure as integer) as pressure,
  cast(humidity as integer) as humidity,
  cast(cloud_all as integer) as cloud_all,
  cast(speed as double) as wind_speed,
  cast(deg as integer) as wind_deg,
  cast(gust as double) as wind_gust,
  cast(id as integer) as weather_id,
  cast(main as varchar) as main,
  cast(description as varchar) as description,
  cast(icon as varchar) as icon,
  cast(city_id as integer) as city_id,
  cast(name as varchar) as name,
  cast(country as varchar) as country,
  cast(population as integer) as population,
  cast(timezone as integer) as timezone,
  cast(sunrise as integer) as sunrise,
  cast(sunset as integer) as sunset,
  cast(lat as double) as coord_lat,
  cast(lon as double) as coord_lon,
  cast(rain_3h as double) as rain_3h,
  cast(partition_date as date) as partition_date
from datalake.raw.weather_raw
where dt not in (select distinct dt from datalake.refined.weather_refined)