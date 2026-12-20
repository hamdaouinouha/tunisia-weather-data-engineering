SELECT
    city,
    weather_time,
    COUNT(*) AS number_of_records
FROM {{ ref('fact_weather') }}
GROUP BY
    city,
    weather_time
HAVING COUNT(*) > 1