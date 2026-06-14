import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

def generate_visualizations():
    cleaned_path = os.path.join("data", "cleaned", "BankChurners_cleaned.csv")
    images_dir = "images"
    os.makedirs(images_dir, exist_ok=True)
    
    print(f"Loading cleaned data from {cleaned_path}...")
    df = pd.read_csv(cleaned_path)
    
    # Establish design theme (curated, harmonious color palette)
    # Active: Sky blue (#4EA8DE), Churned: Rose/Crimson (#E63946)
    sns.set_theme(style="whitegrid")
    plt.rcParams.update({
        'font.sans-serif': 'Arial',
        'font.family': 'sans-serif',
        'figure.titlesize': 14,
        'axes.titlesize': 12,
        'axes.labelsize': 10,
        'xtick.labelsize': 9,
        'ytick.labelsize': 9,
        'legend.fontsize': 9,
        'figure.dpi': 150
    })
    
    palette = {0: '#4EA8DE', 1: '#E63946', 'Existing Customer': '#4EA8DE', 'Attrited Customer': '#E63946'}
    
    # 1. Customer Age Distribution
    plt.figure(figsize=(8, 5))
    sns.histplot(data=df, x='customer_age', kde=True, color='#4EA8DE', bins=20)
    plt.title('Customer Age Distribution', pad=15)
    plt.xlabel('Age')
    plt.ylabel('Count')
    plt.tight_layout()
    plt.savefig(os.path.join(images_dir, '01_customer_age_distribution.png'))
    plt.close()
    
    # 2. Gender Distribution
    plt.figure(figsize=(6, 5))
    gender_counts = df['gender'].value_counts()
    plt.pie(gender_counts, labels=gender_counts.index, autopct='%1.1f%%', startangle=90, colors=['#4EA8DE', '#FFB703'])
    plt.title('Customer Gender Distribution', pad=15)
    plt.tight_layout()
    plt.savefig(os.path.join(images_dir, '02_gender_distribution.png'))
    plt.close()
    
    # 3. Income Category Distribution
    plt.figure(figsize=(8, 5))
    income_order = ['Less than $40K', '$40K - $60K', '$60K - $80K', '$80K - $120K', '$120K+', 'Unknown']
    sns.countplot(data=df, x='income_category', order=income_order, palette='viridis')
    plt.title('Income Category Distribution', pad=15)
    plt.xlabel('Income Category')
    plt.ylabel('Count')
    plt.xticks(rotation=15)
    plt.tight_layout()
    plt.savefig(os.path.join(images_dir, '03_income_category_distribution.png'))
    plt.close()
    
    # 4. Card Category Distribution
    plt.figure(figsize=(7, 5))
    card_order = ['Blue', 'Silver', 'Gold', 'Platinum']
    sns.countplot(data=df, x='card_category', order=card_order, palette='plasma')
    plt.title('Card Category Distribution', pad=15)
    plt.xlabel('Card Category')
    plt.ylabel('Count')
    plt.tight_layout()
    plt.savefig(os.path.join(images_dir, '04_card_category_distribution.png'))
    plt.close()
    
    # 5. Churn by Gender
    plt.figure(figsize=(6, 5))
    gender_churn = pd.crosstab(df['gender'], df['attrition_flag'], normalize='index') * 100
    gender_churn.plot(kind='bar', stacked=True, color=['#E63946', '#4EA8DE'], ax=plt.gca())
    plt.title('Churn Rate by Gender (%)', pad=15)
    plt.xlabel('Gender')
    plt.ylabel('Percentage')
    plt.xticks(rotation=0)
    plt.legend(title='Customer Status', bbox_to_anchor=(1.05, 1), loc='upper left')
    plt.tight_layout()
    plt.savefig(os.path.join(images_dir, '05_churn_by_gender.png'))
    plt.close()
    
    # 6. Churn by Age Group
    plt.figure(figsize=(8, 5))
    age_churn = pd.crosstab(df['age_group'], df['attrition_flag'], normalize='index') * 100
    age_churn.plot(kind='bar', stacked=True, color=['#E63946', '#4EA8DE'], ax=plt.gca())
    plt.title('Churn Rate by Age Group (%)', pad=15)
    plt.xlabel('Age Group')
    plt.ylabel('Percentage')
    plt.xticks(rotation=0)
    plt.legend(title='Customer Status', bbox_to_anchor=(1.05, 1), loc='upper left')
    plt.tight_layout()
    plt.savefig(os.path.join(images_dir, '06_churn_by_age_group.png'))
    plt.close()
    
    # 7. Churn by Income Group
    plt.figure(figsize=(9, 5))
    income_churn = pd.crosstab(df['income_group'], df['attrition_flag'], normalize='index') * 100
    income_churn.plot(kind='bar', stacked=True, color=['#E63946', '#4EA8DE'], ax=plt.gca())
    plt.title('Churn Rate by Income Group (%)', pad=15)
    plt.xlabel('Income Group')
    plt.ylabel('Percentage')
    plt.xticks(rotation=15)
    plt.legend(title='Customer Status', bbox_to_anchor=(1.05, 1), loc='upper left')
    plt.tight_layout()
    plt.savefig(os.path.join(images_dir, '07_churn_by_income_group.png'))
    plt.close()
    
    # 8. Churn by Card Category
    plt.figure(figsize=(7, 5))
    card_churn = pd.crosstab(df['card_category'], df['attrition_flag'], normalize='index') * 100
    card_churn.plot(kind='bar', stacked=True, color=['#E63946', '#4EA8DE'], ax=plt.gca())
    plt.title('Churn Rate by Card Category (%)', pad=15)
    plt.xlabel('Card Category')
    plt.ylabel('Percentage')
    plt.xticks(rotation=0)
    plt.legend(title='Customer Status', bbox_to_anchor=(1.05, 1), loc='upper left')
    plt.tight_layout()
    plt.savefig(os.path.join(images_dir, '08_churn_by_card_category.png'))
    plt.close()
    
    # 9. Credit Limit Distribution
    plt.figure(figsize=(8, 5))
    sns.histplot(data=df, x='credit_limit', hue='attrition_flag', kde=True, palette=palette, bins=30, multiple='stack')
    plt.title('Credit Limit Distribution by Churn Status', pad=15)
    plt.xlabel('Credit Limit')
    plt.ylabel('Count')
    plt.tight_layout()
    plt.savefig(os.path.join(images_dir, '09_credit_limit_distribution.png'))
    plt.close()
    
    # 10. Transaction Amount Distribution
    plt.figure(figsize=(8, 5))
    sns.histplot(data=df, x='total_trans_amt', hue='attrition_flag', kde=True, palette=palette, bins=30, multiple='stack')
    plt.title('Transaction Amount Distribution by Churn Status', pad=15)
    plt.xlabel('Total Transaction Amount ($)')
    plt.ylabel('Count')
    plt.tight_layout()
    plt.savefig(os.path.join(images_dir, '10_transaction_amount_distribution.png'))
    plt.close()
    
    # 11. Transaction Count Distribution
    plt.figure(figsize=(8, 5))
    sns.histplot(data=df, x='total_trans_ct', hue='attrition_flag', kde=True, palette=palette, bins=30, multiple='stack')
    plt.title('Transaction Count Distribution by Churn Status', pad=15)
    plt.xlabel('Total Transaction Count')
    plt.ylabel('Count')
    plt.tight_layout()
    plt.savefig(os.path.join(images_dir, '11_transaction_count_distribution.png'))
    plt.close()
    
    # 12. Correlation Heatmap
    plt.figure(figsize=(10, 8))
    # Select only numeric variables
    num_df = df.select_dtypes(include=['int64', 'float64']).drop(columns=['clientnum'])
    corr = num_df.corr()
    mask = np.triu(np.ones_like(corr, dtype=bool))
    sns.heatmap(corr, mask=mask, annot=True, fmt='.2f', cmap='coolwarm', vmin=-1, vmax=1, annot_kws={"size": 7})
    plt.title('Correlation Heatmap of Numeric Features', pad=15)
    plt.tight_layout()
    plt.savefig(os.path.join(images_dir, '12_correlation_heatmap.png'))
    plt.close()
    
    # 13. Transaction Amount vs Churn
    plt.figure(figsize=(7, 5))
    sns.boxplot(data=df, x='attrition_flag', y='total_trans_amt', palette=palette)
    plt.title('Transaction Amount vs Churn Status', pad=15)
    plt.xlabel('Churn Status')
    plt.ylabel('Total Transaction Amount ($)')
    plt.tight_layout()
    plt.savefig(os.path.join(images_dir, '13_transaction_amount_vs_churn.png'))
    plt.close()
    
    # 14. Inactive Months vs Churn
    plt.figure(figsize=(8, 5))
    inactive_churn = pd.crosstab(df['months_inactive_12_mon'], df['attrition_flag'], normalize='index') * 100
    inactive_churn.plot(kind='bar', stacked=True, color=['#E63946', '#4EA8DE'], ax=plt.gca())
    plt.title('Churn Rate by Inactivity (Months in Past 12 Months) (%)', pad=15)
    plt.xlabel('Months Inactive')
    plt.ylabel('Percentage')
    plt.xticks(rotation=0)
    plt.legend(title='Customer Status', bbox_to_anchor=(1.05, 1), loc='upper left')
    plt.tight_layout()
    plt.savefig(os.path.join(images_dir, '14_inactive_months_vs_churn.png'))
    plt.close()
    
    # 15. Contacts Count vs Churn
    plt.figure(figsize=(8, 5))
    contacts_churn = pd.crosstab(df['contacts_count_12_mon'], df['attrition_flag'], normalize='index') * 100
    contacts_churn.plot(kind='bar', stacked=True, color=['#E63946', '#4EA8DE'], ax=plt.gca())
    plt.title('Churn Rate by Bank Contacts Count (%)', pad=15)
    plt.xlabel('Contacts Count (Past 12 Months)')
    plt.ylabel('Percentage')
    plt.xticks(rotation=0)
    plt.legend(title='Customer Status', bbox_to_anchor=(1.05, 1), loc='upper left')
    plt.tight_layout()
    plt.savefig(os.path.join(images_dir, '15_contacts_count_vs_churn.png'))
    plt.close()
    
    print("All 15 visualizations generated and saved successfully!")

if __name__ == "__main__":
    generate_visualizations()
