
SELECT *
FROM {{ ref('fact_weather') }}
WHERE
    humidity < 0
    OR humidity > 100
    OR temperature < -30
    OR temperature > 60
    OR city IS NULL
    OR weather_time IS NULL
