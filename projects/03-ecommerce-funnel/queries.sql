-- name: channel_funnel
WITH stages AS (
 SELECT channel, COUNT(*) sessions, SUM(product_view) views, SUM(add_to_cart) carts, SUM(checkout) checkouts, SUM(purchase) purchases
 FROM facts GROUP BY channel
)
SELECT *, ROUND(100.0*purchases/sessions,2) conversion_pct,
 ROUND(100.0*carts/NULLIF(views,0),2) view_to_cart_pct,
 ROUND(100.0*purchases/NULLIF(checkouts,0),2) checkout_to_purchase_pct
FROM stages ORDER BY conversion_pct DESC;
-- name: device_monthly_change
WITH monthly AS (
 SELECT substr(date,1,7) month,device,COUNT(*) sessions,100.0*AVG(purchase) conversion_pct
 FROM facts GROUP BY 1,2
)
SELECT *, ROUND(conversion_pct-LAG(conversion_pct) OVER(PARTITION BY device ORDER BY month),2) AS mom_change_pp
FROM monthly ORDER BY device,month;
