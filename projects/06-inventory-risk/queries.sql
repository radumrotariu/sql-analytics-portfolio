-- name: lead_time_coverage
WITH stock AS (
 SELECT *, daily_demand*lead_days AS expected_lead_demand,
        on_hand/NULLIF(daily_demand,0) AS days_cover FROM facts
)
SELECT warehouse, COUNT(*) skus, SUM(CASE WHEN on_hand<expected_lead_demand THEN 1 ELSE 0 END) below_expected,
 ROUND(AVG(days_cover),1) average_days_cover, ROUND(SUM(on_hand*unit_cost),2) inventory_value
FROM stock GROUP BY warehouse ORDER BY below_expected DESC;
-- name: abc_inventory
WITH ranked AS (
 SELECT sku_id,category, on_hand*unit_cost AS value FROM facts
), cumulative AS (
 SELECT *, SUM(value) OVER(ORDER BY value DESC,sku_id)*1.0/SUM(value) OVER() cumulative_share FROM ranked
)
SELECT *, CASE WHEN cumulative_share<=0.8 THEN 'A' WHEN cumulative_share<=0.95 THEN 'B' ELSE 'C' END AS abc_class
FROM cumulative ORDER BY value DESC;
