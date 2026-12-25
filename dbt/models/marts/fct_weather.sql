{{ config(materialized='incremental', unique_key='weather_key') }}
select md5(city || '|' || to_varchar(observed_at)) as weather_key, *
from {{ ref('stg_weather') }}
{% if is_incremental() %}
where observed_at >= (select dateadd(day, -3, max(observed_at)) from {{ this }})
{% endif %}
