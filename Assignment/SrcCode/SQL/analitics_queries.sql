-- Churn Rate by Subscription Type
SELECT 
    Subscription_Type,
    COUNT(*) AS Total_Customers,
    SUM(Churn) AS Churned_Customers,
    ROUND(100.0 * SUM(Churn) / COUNT(*), 2) AS Churn_Rate_Percent
FROM dbo.TransformedCustomers
GROUP BY Subscription_Type
ORDER BY Churn_Rate_Percent DESC;

-- Average Spend and Tenure by Churn Status
SELECT 
    Churn,
    ROUND(AVG(Total_Spend), 2) AS Avg_Spend,
    ROUND(AVG(Tenure_Years), 2) AS Avg_Tenure_Years
FROM dbo.TransformedCustomers
GROUP BY Churn;

-- Correlation Proxy: Activity vs. Churn
SELECT 
    Activity_Score,
    COUNT(*) AS Total_Customers,
    SUM(Churn) AS Churned,
    ROUND(100.0 * SUM(Churn) / COUNT(*), 2) AS Churn_Rate_Percent
FROM dbo.TransformedCustomers
GROUP BY Activity_Score
ORDER BY Activity_Score;

-- Tenure Buckets and Churn
SELECT 
    CASE 
        WHEN Tenure_Years < 1 THEN '0–1 yrs'
        WHEN Tenure_Years BETWEEN 1 AND 3 THEN '1–3 yrs'
        WHEN Tenure_Years BETWEEN 3 AND 5 THEN '3–5 yrs'
        ELSE '5+ yrs'
    END AS Tenure_Bucket,
    COUNT(*) AS Total_Customers,
    SUM(Churn) AS Churned,
    ROUND(100.0 * SUM(Churn) / COUNT(*), 2) AS Churn_Rate_Percent
FROM dbo.TransformedCustomers
GROUP BY 
    CASE 
        WHEN Tenure_Years < 1 THEN '0–1 yrs'
        WHEN Tenure_Years BETWEEN 1 AND 3 THEN '1–3 yrs'
        WHEN Tenure_Years BETWEEN 3 AND 5 THEN '3–5 yrs'
        ELSE '5+ yrs'
    END
ORDER BY Tenure_Bucket;

-- Support Calls vs. Churn
SELECT 
    Support_Calls,
    COUNT(*) AS Total_Customers,
    SUM(Churn) AS Churned,
    ROUND(100.0 * SUM(Churn) / COUNT(*), 2) AS Churn_Rate_Percent
FROM dbo.TransformedCustomers
GROUP BY Support_Calls
ORDER BY Support_Calls;

-- Payment Delay Impact
SELECT 
    Payment_Delay,
    COUNT(*) AS Total_Customers,
    SUM(Churn) AS Churned,
    ROUND(100.0 * SUM(Churn) / COUNT(*), 2) AS Churn_Rate_Percent
FROM dbo.TransformedCustomers
GROUP BY Payment_Delay
ORDER BY Payment_Delay;

-- Gender-Based Churn Analysis
SELECT 
    CASE 
        WHEN Gender_Female = 1 THEN 'Female'
        WHEN Gender_Male = 1 THEN 'Male'
        ELSE 'Unknown'
    END AS Gender,
    COUNT(*) AS Total_Customers,
    SUM(Churn) AS Churned,
    ROUND(100.0 * SUM(Churn) / COUNT(*), 2) AS Churn_Rate_Percent
FROM dbo.TransformedCustomers
GROUP BY 
    CASE 
        WHEN Gender_Female = 1 THEN 'Female'
        WHEN Gender_Male = 1 THEN 'Male'
        ELSE 'Unknown'
    END;

-- Contract Length vs. Churn
SELECT 
    Contract_Length,
    COUNT(*) AS Total_Customers,
    SUM(Churn) AS Churned,
    ROUND(100.0 * SUM(Churn) / COUNT(*), 2) AS Churn_Rate_Percent
FROM dbo.TransformedCustomers
GROUP BY Contract_Length
ORDER BY Contract_Length;