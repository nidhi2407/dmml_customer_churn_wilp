CREATE TABLE TransformedCustomers (
    CustomerID INT PRIMARY KEY,
    Age INT,
    Gender_Male INT,
    Gender_Female INT,
    Tenure INT,
    Tenure_Years FLOAT,
    Usage_Frequency INT,
    Support_Calls INT,
    Activity_Score INT,
    Payment_Delay INT,
    Subscription_Type INT,     -- Label encoded
    Contract_Length INT,       -- Label encoded
    Total_Spend FLOAT,
    Total_Spend_Scaled FLOAT,
    Tenure_Years_Scaled FLOAT,
    Payment_Delay_Scaled FLOAT,
    Last_Interaction INT,
    Churn INT
);