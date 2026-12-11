{{ config(materialized='table') }}

with ranked as (
    select
        *,
        row_number() over (partition by city order by weather_time_local desc) as rn
    from {{ ref('stg_weather_data') }}
)

select
    city,
    count(*)                                  as nb_observations,
    round(min(temperature)::numeric, 1)       as min_temperature,
    round(max(temperature)::numeric, 1)       as max_temperature,
    round(avg(temperature)::numeric, 1)       as avg_temperature,
    round(max(wind_speed)::numeric, 1)        as max_wind_speed,
    max(case when rn = 1 then temperature end)          as latest_temperature,
    max(case when rn = 1 then weather_description end)  as latest_description,
    max(weather_time_local)                   as last_observation_at
from ranked
group by city
order by city
