-- SQL Analysis Queries for Credit Card Customer Churn
-- Works on PostgreSQL, MySQL, and SQLite (via python test harness)

-- ====================================================
-- Q1. Overall Churn Rate
-- ====================================================
SELECT 
    COUNT(*) as total_customers,
    SUM(churn_flag) as churned_customers,
    COUNT(*) - SUM(churn_flag) as active_customers,
    ROUND((SUM(churn_flag) * 100.0) / COUNT(*), 2) as churn_rate_pct
FROM bank_churners;

-- ====================================================
-- Q2. Churn by Gender
-- ====================================================
SELECT 
    gender,
    COUNT(*) as total_customers,
    SUM(churn_flag) as churned_customers,
    ROUND((SUM(churn_flag) * 100.0) / COUNT(*), 2) as churn_rate_pct
FROM bank_churners
GROUP BY gender
ORDER BY churn_rate_pct DESC;

-- ====================================================
-- Q3. Churn by Age Group
-- ====================================================
SELECT 
    age_group,
    COUNT(*) as total_customers,
    SUM(churn_flag) as churned_customers,
    ROUND((SUM(churn_flag) * 100.0) / COUNT(*), 2) as churn_rate_pct
FROM bank_churners
GROUP BY age_group
ORDER BY age_group;

-- ====================================================
-- Q4. Churn by Income Category
-- ====================================================
SELECT 
    income_category,
    COUNT(*) as total_customers,
    SUM(churn_flag) as churned_customers,
    ROUND((SUM(churn_flag) * 100.0) / COUNT(*), 2) as churn_rate_pct
FROM bank_churners
GROUP BY income_category
ORDER BY churn_rate_pct DESC;

-- ====================================================
-- Q5. Churn by Card Category
-- ====================================================
SELECT 
    card_category,
    COUNT(*) as total_customers,
    SUM(churn_flag) as churned_customers,
    ROUND((SUM(churn_flag) * 100.0) / COUNT(*), 2) as churn_rate_pct
FROM bank_churners
GROUP BY card_category
ORDER BY churn_rate_pct DESC;

-- ====================================================
-- Q6. Churn by Education Level
-- ====================================================
SELECT 
    education_level,
    COUNT(*) as total_customers,
    SUM(churn_flag) as churned_customers,
    ROUND((SUM(churn_flag) * 100.0) / COUNT(*), 2) as churn_rate_pct
FROM bank_churners
GROUP BY education_level
ORDER BY churn_rate_pct DESC;

-- ====================================================
-- Q7. Churn by Marital Status
-- ====================================================
SELECT 
    marital_status,
    COUNT(*) as total_customers,
    SUM(churn_flag) as churned_customers,
    ROUND((SUM(churn_flag) * 100.0) / COUNT(*), 2) as churn_rate_pct
FROM bank_churners
GROUP BY marital_status
ORDER BY churn_rate_pct DESC;

-- ====================================================
-- Q8. Top Customer Segments with Highest Churn
-- (Combining Card Category, Income Category, and Gender)
-- ====================================================
SELECT 
    card_category,
    income_category,
    gender,
    COUNT(*) as segment_total_customers,
    SUM(churn_flag) as segment_churned_customers,
    ROUND((SUM(churn_flag) * 100.0) / COUNT(*), 2) as churn_rate_pct
FROM bank_churners
GROUP BY card_category, income_category, gender
HAVING COUNT(*) >= 20 -- Filter out extremely small sample sizes for statistics reliability
ORDER BY churn_rate_pct DESC
LIMIT 10;

-- ====================================================
-- Q9. Average Transaction Amount of Churned vs Active Customers
-- ====================================================
SELECT 
    attrition_flag,
    COUNT(*) as customer_count,
    ROUND(AVG(total_trans_amt), 2) as avg_transaction_amount,
    ROUND(SUM(total_trans_amt), 2) as total_transaction_amount
FROM bank_churners
GROUP BY attrition_flag;

-- ====================================================
-- Q10. Average Credit Limit of Churned vs Active Customers
-- ====================================================
SELECT 
    attrition_flag,
    COUNT(*) as customer_count,
    ROUND(AVG(credit_limit), 2) as avg_credit_limit,
    ROUND(MAX(credit_limit), 2) as max_credit_limit,
    ROUND(MIN(credit_limit), 2) as min_credit_limit
FROM bank_churners
GROUP BY attrition_flag;

-- ====================================================
-- Q11. Relationship Count (Total Products) vs Churn
-- ====================================================
SELECT 
    total_relationship_count,
    COUNT(*) as total_customers,
    SUM(churn_flag) as churned_customers,
    ROUND((SUM(churn_flag) * 100.0) / COUNT(*), 2) as churn_rate_pct
FROM bank_churners
GROUP BY total_relationship_count
ORDER BY total_relationship_count;

-- ====================================================
-- Q12. Inactive Months (Past 12 Months) vs Churn
-- ====================================================
SELECT 
    months_inactive_12_mon,
    COUNT(*) as total_customers,
    SUM(churn_flag) as churned_customers,
    ROUND((SUM(churn_flag) * 100.0) / COUNT(*), 2) as churn_rate_pct
FROM bank_churners
GROUP BY months_inactive_12_mon
ORDER BY months_inactive_12_mon;

-- ====================================================
-- Q13. Contacts with Bank vs Churn
-- ====================================================
SELECT 
    contacts_count_12_mon,
    COUNT(*) as total_customers,
    SUM(churn_flag) as churned_customers,
    ROUND((SUM(churn_flag) * 100.0) / COUNT(*), 2) as churn_rate_pct
FROM bank_churners
GROUP BY contacts_count_12_mon
ORDER BY contacts_count_12_mon;

-- ====================================================
-- Q14. Rank Customers by Transaction Amount
-- (Demonstrating Window Functions: RANK, DENSE_RANK, ROW_NUMBER)
-- ====================================================
SELECT 
    clientnum,
    attrition_flag,
    total_trans_amt,
    RANK() OVER (ORDER BY total_trans_amt DESC) as trans_rank,
    DENSE_RANK() OVER (ORDER BY total_trans_amt DESC) as trans_dense_rank,
    ROW_NUMBER() OVER (ORDER BY total_trans_amt DESC) as trans_row_num
FROM bank_churners
ORDER BY total_trans_amt DESC
LIMIT 10;

-- ====================================================
-- Q15. Segment Customers dynamically into High, Medium, Low Value
-- (Using CTEs, window functions (PERCENT_RANK), and CASE WHEN)
-- High Value: Top 20% by transaction amount
-- Medium Value: Next 50%
-- Low Value: Bottom 30%
-- ====================================================
WITH CustomerRankings AS (
    SELECT 
        clientnum,
        attrition_flag,
        churn_flag,
        total_trans_amt,
        PERCENT_RANK() OVER (ORDER BY total_trans_amt DESC) as pct_rank
    FROM bank_churners
),
CustomerSegments AS (
    SELECT 
        clientnum,
        attrition_flag,
        churn_flag,
        total_trans_amt,
        CASE 
            WHEN pct_rank <= 0.20 THEN 'High Value'
            WHEN pct_rank <= 0.70 THEN 'Medium Value'
            ELSE 'Low Value'
        END as calculated_segment
    FROM CustomerRankings
)
SELECT 
    calculated_segment,
    COUNT(*) as total_customers,
    SUM(churn_flag) as churned_customers,
    ROUND((SUM(churn_flag) * 100.0) / COUNT(*), 2) as churn_rate_pct,
    ROUND(AVG(total_trans_amt), 2) as avg_transaction_amount
FROM CustomerSegments
GROUP BY calculated_segment
ORDER BY avg_transaction_amount DESC;
