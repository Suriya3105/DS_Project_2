queries = {

# ---------------------------------------------------
# CUSTOMER & ORDER ANALYSIS
# ---------------------------------------------------

"1. Top spending customers": """

SELECT Customer_ID,
       SUM(Final_Amount) AS total_spent
FROM food_orders
GROUP BY Customer_ID
ORDER BY total_spent DESC
LIMIT 10;

""",

"2. Age group vs order value": """

SELECT Customer_Age_Group,
       AVG(Final_Amount) AS avg_order_value
FROM food_orders
GROUP BY Customer_Age_Group
ORDER BY avg_order_value DESC;

""",

"3. Weekend vs weekday order patterns": """

SELECT Order_Day_Type,
       COUNT(*) AS total_orders,
       SUM(Final_Amount) AS total_revenue
FROM food_orders
GROUP BY Order_Day_Type;

""",

# ---------------------------------------------------
# REVENUE & PROFIT ANALYSIS
# ---------------------------------------------------

"4. Monthly revenue trends": """

SELECT Month,
       SUM(Final_Amount) AS monthly_revenue
FROM food_orders
GROUP BY Month
ORDER BY monthly_revenue DESC;

""",

"5. Impact of discounts on profit": """

SELECT Discount_Category,
       AVG(Profit_Margin_Percentage) AS avg_profit_margin,
       SUM(Final_Amount) AS total_revenue
FROM food_orders
GROUP BY Discount_Category
ORDER BY avg_profit_margin DESC;

""",

"6. High-revenue cities and cuisines": """

SELECT City,
       Cuisine_Type,
       SUM(Final_Amount) AS total_revenue
FROM food_orders
GROUP BY City, Cuisine_Type
ORDER BY total_revenue DESC;

""",

# ---------------------------------------------------
# DELIVERY PERFORMANCE
# ---------------------------------------------------

"7. Average delivery time by city": """

SELECT City,
       AVG(Delivery_Time_Minutes) AS avg_delivery_time
FROM food_orders
GROUP BY City
ORDER BY avg_delivery_time;

""",

"8. Distance vs delivery delay analysis": """

SELECT Distance_km,
       AVG(Delivery_Time_Minutes) AS avg_delivery_time,
       AVG(Delivery_Delay_Minutes) AS avg_delay
FROM food_orders
GROUP BY Distance_km
ORDER BY Distance_km;

""",

"9. Delivery rating vs delivery time": """

SELECT Delivery_Rating,
       AVG(Delivery_Time_Minutes) AS avg_delivery_time
FROM food_orders
GROUP BY Delivery_Rating
ORDER BY Delivery_Rating DESC;

""",

# ---------------------------------------------------
# RESTAURANT PERFORMANCE
# ---------------------------------------------------

"10. Top-rated restaurants": """

SELECT Restaurant_Name,
       AVG(Restaurant_Rating) AS avg_rating
FROM food_orders
GROUP BY Restaurant_Name
ORDER BY avg_rating DESC
LIMIT 10;

""",

"11. Cancellation rate by restaurant": """

SELECT Restaurant_Name,
       COUNT(*) AS total_orders,
       SUM(CASE WHEN Order_Status = 'Cancelled' THEN 1 ELSE 0 END) AS cancelled_orders,
       ROUND(
           100.0 * SUM(CASE WHEN Order_Status = 'Cancelled' THEN 1 ELSE 0 END) / COUNT(*), 2
       ) AS cancellation_rate
FROM food_orders
GROUP BY Restaurant_Name
ORDER BY cancellation_rate DESC;

""",

"12. Cuisine-wise performance": """

SELECT Cuisine_Type,
       COUNT(*) AS total_orders,
       SUM(Final_Amount) AS total_revenue,
       AVG(Restaurant_Rating) AS avg_rating
FROM food_orders
GROUP BY Cuisine_Type
ORDER BY total_revenue DESC;

""",

# ---------------------------------------------------
# OPERATIONAL INSIGHTS
# ---------------------------------------------------

"13. Peak hour demand analysis": """

SELECT Order_Hour,
       COUNT(*) AS total_orders
FROM food_orders
GROUP BY Order_Hour
ORDER BY total_orders DESC;

""",

"14. Payment mode preferences": """

SELECT Payment_Mode,
       COUNT(*) AS total_orders,
       SUM(Final_Amount) AS total_revenue
FROM food_orders
GROUP BY Payment_Mode
ORDER BY total_orders DESC;

""",

"15. Cancellation reason analysis": """

SELECT Cancellation_Reason,
       COUNT(*) AS total_cancellations
FROM food_orders
WHERE Order_Status = 'Cancelled'
GROUP BY Cancellation_Reason
ORDER BY total_cancellations DESC;

"""

}
