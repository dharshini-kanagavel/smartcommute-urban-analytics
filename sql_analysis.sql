SELECT 
    r.route_name,
    COUNT(t.trip_id) AS total_trips,
    ROUND(AVG(t.delay_minutes), 2) AS avg_delay,
    SUM(CASE WHEN t.on_time = 0 THEN 1 ELSE 0 END) AS delayed_trips
FROM trips t
JOIN routes r ON t.route_id = r.route_id
GROUP BY r.route_name
ORDER BY avg_delay DESC;
SELECT 
    r.route_name,
    ROUND(AVG(t.delay_minutes), 2) AS avg_delay,
    RANK() OVER (ORDER BY AVG(t.delay_minutes) DESC) AS delay_rank
FROM trips t
JOIN routes r ON t.route_id = r.route_id
GROUP BY r.route_name;
WITH peak_analysis AS (
    SELECT 
        is_peak_hour,
        ROUND(AVG(delay_minutes), 2) AS avg_delay,
        ROUND(AVG(passenger_count), 0) AS avg_passengers,
        COUNT(*) AS total_trips
    FROM trips
    GROUP BY is_peak_hour
)
SELECT 
    CASE WHEN is_peak_hour = 1 THEN 'Peak Hour' ELSE 'Non Peak Hour' END AS time_type,
    avg_delay,
    avg_passengers,
    total_trips
FROM peak_analysis;
SELECT 
    weather,
    ROUND(AVG(delay_minutes), 2) AS avg_delay,
    COUNT(*) AS total_trips,
    ROUND(
        (COUNT(*) * 100.0) / (SELECT COUNT(*) FROM trips), 1
    ) AS percentage_of_trips
FROM trips
GROUP BY weather
ORDER BY avg_delay DESC;
WITH driver_stats AS (
    SELECT 
        d.driver_name,
        d.shift,
        ROUND(AVG(t.delay_minutes), 2) AS avg_delay,
        ROUND(AVG(f.rating), 2) AS avg_rating,
        COUNT(t.trip_id) AS total_trips
    FROM trips t
    JOIN drivers d ON t.driver_id = d.driver_id
    LEFT JOIN feedback f ON t.trip_id = f.trip_id
    GROUP BY d.driver_name, d.shift
)
SELECT 
    driver_name,
    shift,
    avg_delay,
    avg_rating,
    total_trips,
    RANK() OVER (ORDER BY avg_rating DESC) AS performance_rank
FROM driver_stats
ORDER BY performance_rank;