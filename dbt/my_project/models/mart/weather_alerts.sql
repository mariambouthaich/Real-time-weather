{{ config(materialized='table') }}

-- Seuils configurables via dbt_project.yml (vars) ou --vars en ligne de commande
{% set wind_threshold = var('wind_alert_kmh', 40) %}
{% set hot_threshold  = var('heat_alert_c', 35) %}
{% set cold_threshold = var('cold_alert_c', 3) %}

select
    id,
    city,
    weather_time_local,
    temperature,
    wind_speed,
    case
        when wind_speed >= {{ wind_threshold }} then 'Vent fort'
        when temperature >= {{ hot_threshold }}  then 'Forte chaleur'
        when temperature <= {{ cold_threshold }} then 'Froid'
    end as alert_type
from {{ ref('stg_weather_data') }}
where wind_speed >= {{ wind_threshold }}
   or temperature >= {{ hot_threshold }}
   or temperature <= {{ cold_threshold }}
