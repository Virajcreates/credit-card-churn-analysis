import os
import pandas as pd
import numpy as np

def clean_data():
    raw_path = os.path.join("data", "raw", "BankChurners.csv")
    cleaned_dir = os.path.join("data", "cleaned")
    cleaned_path = os.path.join(cleaned_dir, "BankChurners_cleaned.csv")
    
    print(f"Loading raw data from {raw_path}...")
    df = pd.read_csv(raw_path)
    print(f"Raw dataset shape: {df.shape}")
    
    # 1. Drop Naive Bayes columns if they exist
    nb_cols = [col for col in df.columns if col.startswith("Naive_Bayes_Classifier")]
    if nb_cols:
        print(f"Dropping {len(nb_cols)} Naive Bayes columns: {nb_cols}")
        df = df.drop(columns=nb_cols)
    
    # 2. Standardize column names (lowercase and snake_case)
    df.columns = [col.lower().strip() for col in df.columns]
    print("Standardized column names.")
    
    # 3. Check for duplicates
    duplicates = df.duplicated(subset=['clientnum']).sum()
    print(f"Duplicate records found by clientnum: {duplicates}")
    if duplicates > 0:
        df = df.drop_duplicates(subset=['clientnum'])
        print(f"Removed duplicates. New shape: {df.shape}")
        
    # 4. Check for missing values (or "Unknown" strings)
    print("Missing values per column:")
    print(df.isnull().sum())
    
    # Analyze "Unknown" strings in categorical columns
    categorical_cols = df.select_dtypes(include=['object']).columns
    print("\nCategorical columns values check:")
    for col in categorical_cols:
        unknown_count = (df[col] == 'Unknown').sum()
        print(f"  {col}: {unknown_count} 'Unknown' values out of {len(df)}")
        
    # 5. Handle outliers in numeric columns
    # We will keep outliers but document them. We'll add outlier flag columns for analysis.
    numeric_cols = ['customer_age', 'dependent_count', 'months_on_book', 'total_relationship_count',
                    'months_inactive_12_mon', 'contacts_count_12_mon', 'credit_limit',
                    'total_revolving_bal', 'avg_open_to_buy', 'total_amt_chng_q4_q1',
                    'total_trans_amt', 'total_trans_ct', 'total_ct_chng_q4_q1', 'avg_utilization_ratio']
    
    print("\nDetecting outliers using IQR (for documentation):")
    for col in numeric_cols:
        q1 = df[col].quantile(0.25)
        q3 = df[col].quantile(0.75)
        iqr = q3 - q1
        lower_bound = q1 - 1.5 * iqr
        upper_bound = q3 + 1.5 * iqr
        outliers = ((df[col] < lower_bound) | (df[col] > upper_bound)).sum()
        print(f"  {col}: {outliers} outliers detected (bounds: [{lower_bound:.2f}, {upper_bound:.2f}])")

    # 6. Create Derived Columns
    
    # Churn_Flag (1/0)
    # Attrition_Flag has values 'Existing Customer' and 'Attrited Customer'
    df['churn_flag'] = df['attrition_flag'].apply(lambda x: 1 if x == 'Attrited Customer' else 0)
    print("\nCreated 'churn_flag' column.")
    
    # Age_Group
    def categorize_age(age):
        if age < 30:
            return '<30'
        elif 30 <= age < 40:
            return '30-39'
        elif 40 <= age < 50:
            return '40-49'
        elif 50 <= age < 60:
            return '50-59'
        else:
            return '60+'
            
    df['age_group'] = df['customer_age'].apply(categorize_age)
    # Set categorical order
    df['age_group'] = pd.Categorical(df['age_group'], categories=['<30', '30-39', '40-49', '50-59', '60+'], ordered=True)
    print("Created 'age_group' column.")
    
    # Income_Group
    # Retain and standardize Income_Category
    # Order: Less than $40K, $40K - $60K, $60K - $80K, $80K - $120K, $120K+, Unknown
    df['income_group'] = df['income_category']
    df['income_group'] = pd.Categorical(df['income_group'], 
                                        categories=['Less than $40K', '$40K - $60K', '$60K - $80K', '$80K - $120K', '$120K+', 'Unknown'], 
                                        ordered=True)
    print("Created 'income_group' column.")
    
    # Customer_Value_Segment
    # High Value: Top 20% Transaction Amount (Total_Trans_Amt)
    # Medium Value: Middle 50%
    # Low Value: Bottom 30%
    p30 = df['total_trans_amt'].quantile(0.30)
    p80 = df['total_trans_amt'].quantile(0.80)
    
    def value_segment(amt):
        if amt >= p80:
            return 'High Value'
        elif amt >= p30:
            return 'Medium Value'
        else:
            return 'Low Value'
            
    df['customer_value_segment'] = df['total_trans_amt'].apply(value_segment)
    df['customer_value_segment'] = pd.Categorical(df['customer_value_segment'],
                                                  categories=['High Value', 'Medium Value', 'Low Value'],
                                                  ordered=True)
    print("Created 'customer_value_segment' column.")
    
    # Risk Categories (High Risk: Inactive > 3 months, Medium: 1-3 months, Low: < 1 month)
    def risk_segment(months):
        if months > 3:
            return 'High Risk'
        elif months >= 1:
            return 'Medium Risk'
        else:
            return 'Low Risk'
            
    df['risk_category'] = df['months_inactive_12_mon'].apply(risk_segment)
    df['risk_category'] = pd.Categorical(df['risk_category'],
                                         categories=['High Risk', 'Medium Risk', 'Low Risk'],
                                         ordered=True)
    print("Created 'risk_category' column.")
    
    # 7. Save Cleaned Data
    os.makedirs(cleaned_dir, exist_ok=True)
    df.to_csv(cleaned_path, index=False)
    print(f"\nSuccessfully cleaned and saved dataset to: {cleaned_path}")
    print(f"Cleaned dataset shape: {df.shape}")
    print(df.head(2))

if __name__ == "__main__":
    clean_data()
