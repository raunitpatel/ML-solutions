SELECT month, revenue, LAG(revenue) OVER (ORDER BY month) as prev_revenue
from monthly_sales
