WITH source AS (

    SELECT *
    FROM {{ source('weather', 'weather_current') }}

),

renamed AS (

    SELECT
        city,
        latitude,
        longitude,
        CAST(weather_time AS TIMESTAMP) AS weather_time,
        temperature,
        humidity,
        apparent_temperature,
        precipitation,
        wind_speed

    FROM source

)

SELECT *
FROM renamed
