-- SQL Schema for Credit Card Customer Churn Analysis
-- Compatible with PostgreSQL, MySQL, and SQLite

-- Drop table if exists to allow clean re-runs
DROP TABLE IF EXISTS bank_churners;

CREATE TABLE bank_churners (
    clientnum BIGINT PRIMARY KEY,
    attrition_flag VARCHAR(50) NOT NULL,
    customer_age INT NOT NULL,
    gender VARCHAR(10) NOT NULL,
    dependent_count INT NOT NULL,
    education_level VARCHAR(50) NOT NULL,
    marital_status VARCHAR(50) NOT NULL,
    income_category VARCHAR(50) NOT NULL,
    card_category VARCHAR(50) NOT NULL,
    months_on_book INT NOT NULL,
    total_relationship_count INT NOT NULL,
    months_inactive_12_mon INT NOT NULL,
    contacts_count_12_mon INT NOT NULL,
    credit_limit DECIMAL(15, 2) NOT NULL,
    total_revolving_bal DECIMAL(15, 2) NOT NULL,
    avg_open_to_buy DECIMAL(15, 2) NOT NULL,
    total_amt_chng_q4_q1 DECIMAL(15, 4) NOT NULL,
    total_trans_amt DECIMAL(15, 2) NOT NULL,
    total_trans_ct INT NOT NULL,
    total_ct_chng_q4_q1 DECIMAL(15, 4) NOT NULL,
    avg_utilization_ratio DECIMAL(15, 4) NOT NULL,
    -- Feature Engineered derived columns
    churn_flag INT NOT NULL,
    age_group VARCHAR(20) NOT NULL,
    income_group VARCHAR(50) NOT NULL,
    customer_value_segment VARCHAR(50) NOT NULL,
    risk_category VARCHAR(50) NOT NULL
);
