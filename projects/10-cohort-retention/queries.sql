-- name: cohort_retention
WITH RECURSIVE ages(age) AS (SELECT 0 UNION ALL SELECT age+1 FROM ages WHERE age<23),
sizes AS (SELECT cohort_month,COUNT(DISTINCT customer_id) cohort_size FROM facts WHERE month_age=0 GROUP BY cohort_month),
activity AS (SELECT cohort_month,month_age,COUNT(DISTINCT customer_id) active FROM facts GROUP BY 1,2)
SELECT s.cohort_month,a.age month_age,s.cohort_size,COALESCE(t.active,0) active,
ROUND(100.0*COALESCE(t.active,0)/s.cohort_size,2) retention_pct
FROM sizes s CROSS JOIN ages a LEFT JOIN activity t ON t.cohort_month=s.cohort_month AND t.month_age=a.age
WHERE date(s.cohort_month||'-01','+'||a.age||' months')<=date('2025-12-01')
ORDER BY 1,2;
-- name: revenue_by_cohort
SELECT cohort_month, COUNT(DISTINCT customer_id) acquired_customers, ROUND(SUM(revenue),2) observed_revenue,
ROUND(SUM(revenue)/COUNT(DISTINCT customer_id),2) observed_revenue_per_customer
FROM facts GROUP BY cohort_month ORDER BY cohort_month;
