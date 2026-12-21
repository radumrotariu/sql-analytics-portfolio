-- name: visitor_conversion
-- Weighted rates from aggregated data; a group is not one session.
SELECT visitor_type, SUM(sessions) AS sessions, SUM(purchases) AS purchases,
       1.0*SUM(purchases)/NULLIF(SUM(sessions),0) AS conversion_rate,
       SUM(bounce_sum)/NULLIF(SUM(sessions),0) AS avg_bounce_rate
FROM facts GROUP BY visitor_type ORDER BY conversion_rate DESC;

-- name: page_depth
SELECT page_band, SUM(sessions) AS sessions,
       1.0*SUM(purchases)/NULLIF(SUM(sessions),0) AS conversion_rate
FROM facts GROUP BY page_band ORDER BY conversion_rate DESC;

-- name: monthly_change
-- Calculate monthly conversion and period-over-period change using LAG.
WITH monthly AS (
  SELECT month,SUM(sessions) AS sessions,SUM(purchases) AS purchases,
         1.0*SUM(purchases)/NULLIF(SUM(sessions),0) AS rate
  FROM facts GROUP BY month
)
SELECT *, 100*(rate-LAG(rate) OVER (ORDER BY month)) AS change_pp
FROM monthly ORDER BY month;

-- name: segment_rank
WITH segments AS (
  SELECT visitor_type,weekend,page_band,SUM(sessions) AS sessions,
         1.0*SUM(purchases)/NULLIF(SUM(sessions),0) AS rate
  FROM facts GROUP BY visitor_type,weekend,page_band
  HAVING SUM(sessions)>=100
)
SELECT *,DENSE_RANK() OVER (ORDER BY rate DESC) AS conversion_rank
FROM segments ORDER BY conversion_rank;
