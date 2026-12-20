{{ config(materialized='table') }}
WITH weather AS (

    SELECT *
    FROM {{ ref('stg_weather') }}

),

final AS (

    SELECT
        city,
        latitude,
        longitude,
        weather_time,

        temperature,
        humidity,
        apparent_temperature,
        precipitation,
        wind_speed,

        EXTRACT(YEAR FROM weather_time) AS weather_year,
        EXTRACT(MONTH FROM weather_time) AS weather_month,
        EXTRACT(DAY FROM weather_time) AS weather_day,
        EXTRACT(HOUR FROM weather_time) AS weather_hour

    FROM weather

)

SELECT *
FROM final
