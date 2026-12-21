-- name: retention
-- Exclude partial Dec 2011. Generate a complete eligible cohort/age grid
-- so zero-activity months remain zeros, not missing rows or missing cohorts.
WITH RECURSIVE
purchases AS (SELECT * FROM facts WHERE month<='2011-11'),
firsts AS (SELECT customer_id,MIN(month) AS cohort_month FROM purchases GROUP BY customer_id),
sizes AS (SELECT cohort_month,COUNT(*) AS cohort_size FROM firsts GROUP BY cohort_month),
ages(n) AS (SELECT 0 UNION ALL SELECT n+1 FROM ages WHERE n<11),
grid AS (
 SELECT cohort_month,cohort_size,n AS month_age,
        strftime('%Y-%m',date(cohort_month||'-01','+'||n||' months')) AS activity_month
 FROM sizes CROSS JOIN ages
 WHERE date(cohort_month||'-01','+'||n||' months')<=date('2011-11-01')
),
active AS (
 SELECT f.cohort_month,p.month AS activity_month,COUNT(DISTINCT p.customer_id) AS active_customers
 FROM purchases p JOIN firsts f USING(customer_id) GROUP BY f.cohort_month,p.month
)
SELECT g.*,COALESCE(a.active_customers,0) AS active_customers,
       1.0*COALESCE(a.active_customers,0)/g.cohort_size AS retention_rate
FROM grid g LEFT JOIN active a USING(cohort_month,activity_month)
ORDER BY cohort_month,month_age;

-- name: pooled_retention
-- Eligible denominators depend on age. Pooled rates weight by cohort size.
WITH RECURSIVE
p AS (SELECT * FROM facts WHERE month<='2011-11'),
f AS (SELECT customer_id,MIN(month) cohort_month FROM p GROUP BY customer_id),
s AS (SELECT cohort_month,COUNT(*) cohort_size FROM f GROUP BY cohort_month),
ages(n) AS (SELECT 0 UNION ALL SELECT n+1 FROM ages WHERE n<11),
g AS (
 SELECT cohort_month,cohort_size,n month_age,strftime('%Y-%m',date(cohort_month||'-01','+'||n||' months')) activity_month
 FROM s CROSS JOIN ages WHERE date(cohort_month||'-01','+'||n||' months')<=date('2011-11-01')
),
a AS (
 SELECT f.cohort_month,p.month activity_month,COUNT(DISTINCT p.customer_id) active_customers FROM p JOIN f USING(customer_id) GROUP BY f.cohort_month,p.month
)
SELECT g.month_age,SUM(g.cohort_size) eligible_customers,SUM(COALESCE(a.active_customers,0)) active_customers,
       1.0*SUM(COALESCE(a.active_customers,0))/SUM(g.cohort_size) retention_rate
FROM g LEFT JOIN a USING(cohort_month,activity_month) GROUP BY g.month_age ORDER BY g.month_age;

-- name: repeat_purchase
WITH customers AS (
 SELECT customer_id,COUNT(*) AS buying_months,SUM(sales_gbp) AS total_sales_gbp
 FROM facts WHERE month<='2011-11' GROUP BY customer_id
)
SELECT buying_months,COUNT(*) AS customers,SUM(total_sales_gbp) AS total_sales_gbp
FROM customers GROUP BY buying_months ORDER BY buying_months;
