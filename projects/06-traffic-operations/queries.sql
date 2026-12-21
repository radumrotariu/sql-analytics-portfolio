-- name: hourly_profile
-- Weight each group by observed hours; missing observations are not zeros.
WITH days AS (
 SELECT CASE WHEN substr(weekday,1,1) IN ('6','7') THEN 'Weekend'
        ELSE 'Weekday' END AS day_type,hour,observed_hours,vehicle_sum FROM facts
)
SELECT day_type,hour,SUM(observed_hours) AS observed_hours,
       SUM(vehicle_sum)/NULLIF(SUM(observed_hours),0) AS avg_vehicles
FROM days GROUP BY day_type,hour ORDER BY day_type,hour;

-- name: peak_hours
WITH grouped AS (
 SELECT weekday,hour,SUM(observed_hours) AS hours,
        SUM(vehicle_sum)/NULLIF(SUM(observed_hours),0) AS avg_vehicles
 FROM facts GROUP BY weekday,hour
), ranked AS (
 SELECT *,ROW_NUMBER() OVER(PARTITION BY weekday ORDER BY avg_vehicles DESC,hour) AS rn
 FROM grouped
)
SELECT weekday,hour,hours,avg_vehicles FROM ranked WHERE rn=1 ORDER BY avg_vehicles DESC;

-- name: monthly_change
WITH monthly AS (
 SELECT month,SUM(observed_hours) observed_hours,
        SUM(vehicle_sum)/NULLIF(SUM(observed_hours),0) avg_vehicles
 FROM facts GROUP BY month
)
SELECT *,avg_vehicles-LAG(avg_vehicles) OVER(ORDER BY month) AS change_vehicles
FROM monthly ORDER BY month;
