# Credit Card Customer Churn Analysis & Retention Strategy

An end-to-end customer analytics and decision support system designed to identify why credit card customers are leaving (attrition), segment vulnerable customer bases, evaluate the financial impact of churn, and provide proactive data-driven retention solutions.

---

## 1. Project Overview & Business Problem

A credit card company is experiencing notable customer attrition, resulting in direct revenue loss, reduced customer lifetime value (LTV), and increased customer acquisition costs (CAC). 

### Business Goals:
1. **Identify Attrition Drivers**: Understand the core behavioral indicators causing customers to close accounts.
2. **Isolate High-Risk Segments**: Detail demographic and account-based groups with disproportionately high churn.
3. **Quantify Financial Leakage**: Estimate the total lost revenue volume stemming from attrited customers.
4. **Develop Actionable Interventions**: Design tailored retention campaigns for specific risk categories.
5. **Provide Decision Support Tools**: Build an executive-level interactive dashboard for business leadership.

---

## 2. Dataset Description

The analysis uses the **BankChurners Dataset** (from Kaggle), consisting of **10,127 customer profiles** with 21 core features:
* **Demographics**: `Customer_Age`, `Gender`, `Dependent_count`, `Education_Level`, `Marital_Status`, `Income_Category`.
* **Account Properties**: `CLIENTNUM`, `Card_Category`, `Months_on_book`, `Total_Relationship_Count` (products held), `Credit_Limit`, `Avg_Open_To_Buy`, `Avg_Utilization_Ratio`.
* **Behavior Metrics (Past 12 Months)**: `Months_Inactive_12_mon`, `Contacts_Count_12_mon`, `Total_Revolving_Bal`, `Total_Amt_Chng_Q4_Q1` (spend ratio), `Total_Trans_Amt`, `Total_Trans_Ct`, `Total_Ct_Chng_Q4_Q1` (transaction count ratio).
* **Target variable**: `Attrition_Flag` ('Existing Customer' vs 'Attrited Customer').

---

## 3. Technology Stack & Tools Used

* **Data Engineering & Cleaning**: Python (Pandas, NumPy, OpenPyXL)
* **Exploratory Analysis & Plots**: Jupyter Notebooks, Matplotlib, Seaborn, Plotly
* **Structured Analytics & SQL**: SQL Scripts (PostgreSQL/MySQL syntax) validated via a Python SQLite test harness
* **Executive Presentation**: Streamlit (Premium Interactive Web Application)
* **Programmatic Reports**: ReportLab (PDF compilation), python-pptx (PowerPoint slides generation)

---

## 4. Methodology & Data Cleaning

Data preparation is documented in [data_cleaning.ipynb](notebooks/data_cleaning.ipynb) and automated via `src/data_cleaning.py`. The cleaning routine executes:
1. **Column Standardisation**: Converted all column names to lowercase snake_case for readability.
2. **Irrelevant Column Removal**: Dropped two Naive Bayes classifier columns included in the raw Kaggle file.
3. **Data Integrity Checks**: Verified zero duplicates by `clientnum` and zero standard nulls.
4. **Outlier Documentation**: Audited numeric columns using IQR (outliers in spend/credit limits are kept as they contain critical churn patterns).
5. **Feature Engineering**: Created 5 derived columns:
   * `churn_flag`: `1` if attrition status is 'Attrited Customer', else `0`.
   * `age_group`: Banded ages (`<30`, `30-39`, `40-49`, `50-59`, `60+`).
   * `income_group`: Standardized ordered income brackets.
   * `customer_value_segment`: `High Value` (top 20% by total trans amount), `Medium Value` (middle 50%), `Low Value` (bottom 30%).
   * `risk_category`: `High Risk` (inactivity > 3m), `Medium Risk` (inactivity 1-3m), `Low Risk` (inactivity < 1m).

---

## 5. SQL & Python Analytical Findings

The repository contains standard SQL queries in [analysis_queries.sql](sql/analysis_queries.sql) and full EDA in [exploratory_analysis.ipynb](notebooks/exploratory_analysis.ipynb). 

### Key Business Insights:

* **Customer Baseline**: The cohort churn rate is **16.07%** (1,627 out of 10,127 customers).
* **Friction Contact Trigger**: Churn rises exponentially with service contact frequency:
  * 0–1 contacts: ~1.7%–7.2% Churn
  * 4 contacts: **22.63%** Churn
  * 5 contacts: **33.52%** Churn
  * 6 contacts: **100.00% Churn**
* **Inactivity Risk**: Customers who are inactive for **3 months** hit a **21.48%** churn rate, spiking to **29.89%** by Month 4 and **51.72%** for immediate inactivity (Month 0 indicates immediate account block/dormancy).
* **Card Tier Churn**: High-tier cardholders are surprisingly vulnerable: **25.00% of Platinum cardholders** and **18.10% of Gold cardholders** attrite.
* **Relationship Count Correlation**: Churn drops as customers adopt more products:
  * 1 product held: **25.60%** Churn
  * 2 products held: **27.84%** Churn
  * 6 products held: **10.50%** Churn
* **Dynamic Value Segments (Q15 Outcome)**:
  * **Low Value Segment**: **29.29% Churn Rate** (889 out of 3,035 customers).
  * **Medium Value Segment**: **9.38% Churn Rate** (475 out of 5,064 customers).
  * **High Value Segment**: **12.97% Churn Rate** (263 out of 2,028 customers).
* **Revenue Impact**: Churned customers resulted in a total transaction volume leakage of **$5,035,607.00** (approx. 11.3% of the portfolio's total potential volume of $44.6M).

---

## 6. Project Visualizations

Visualizations are saved under the [images/](images/) directory. Key highlights:

| Churn by Inactivity Months | Churn by Contacts Count | Correlation Heatmap |
|---|---|---|
| ![Inactivity Churn](images/14_inactive_months_vs_churn.png) | ![Contacts Churn](images/15_contacts_count_vs_churn.png) | ![Correlation Heatmap](images/12_correlation_heatmap.png) |

---

## 7. Strategic Retention Action Plan

We propose a targeted retention playbook based on segmented client behaviors:

| Segment | Risk Characteristics | Proposed Actions |
|---|---|---|
| **High support friction** | Contacts count >= 4 | **Friction Outreach**: Route clients reaching 3 contacts to high-priority resolution desks. Automatically waive annual fees as a recovery gesture. |
| **Early Inactivity** | Months inactive = 2 | **Early Warning Interventions**: Trigger automated email check-ins and merchant-specific swipe rewards when account inactivity hits 2 months. |
| **High-Value Churn** | Gold/Platinum card status | **Tier Benefit Enhancements**: Issue personalized reward point multiplier promotions on travel/dining categories, and extend priority phone concierge services. |
| **Low Activity (Swipe Boost)** | Total transactions count < 35 | **Cashback Swiping Campaigns**: Proactively prompt swiping actions with cashback offers on recurring spends (utilities, groceries). |

---

## 8. Repository Structure

```
Credit_Card_Churn_Project/
├── data/
│   ├── raw/                  # Contains downloaded raw BankChurners.csv
│   └── cleaned/              # Contains data-cleaned output BankChurners_cleaned.csv
├── sql/
│   ├── schema.sql            # Table definition script (Postgres/MySQL compatible)
│   └── analysis_queries.sql  # 15 analytical SQL queries
├── notebooks/
│   ├── data_cleaning.ipynb   # Data cleaning interactive notebook
│   └── exploratory_analysis.ipynb # Visualizations and business analysis notebook
├── dashboard/
│   └── app.py                # Streamlit multi-page executive portal
├── reports/
│   ├── executive_summary.pdf # Programmatically compiled executive PDF report
│   └── presentation.pptx     # Programmatically compiled widescreen PPTX slides
├── src/
│   ├── data_fetch.py         # Pulls dataset mirror from github
│   ├── data_cleaning.py      # Automated Python cleaning routine
│   ├── generate_charts.py    # Automated visualization export script
│   ├── test_sql.py           # SQLite in-memory validation runner
│   ├── compile_pdf.py        # ReportLab PDF building script
│   └── compile_pptx.py       # Python-pptx building script
├── images/                   # PNG chart exports
├── requirements.txt          # Python packages list
└── README.md                 # Project README documentation
```

---

## 9. Setup & How to Run

### Step 1: Clone and Install Dependencies
Ensure you have Python 3.8+ installed. Run:
```bash
pip install -r requirements.txt
```

### Step 2: Fetch and Preprocess Data
Download the Kaggle raw data, run the cleaning pipeline, and generate charts:
```bash
python src/data_fetch.py
python src/data_cleaning.py
python src/generate_charts.py
```

### Step 3: Run Database Queries & Verification
Load the cleaned CSV data into an in-memory database and test all 15 queries:
```bash
python src/test_sql.py
```

### Step 4: Build Deliverables (PDF & PPTX)
Programmatically compile the executive reports:
```bash
python src/compile_pdf.py
python src/compile_pptx.py
```
The deliverables will be generated under the `reports/` folder.

### Step 5: Launch the Interactive Dashboard
To browse KPIs, demographic profiles, behavior charts, and play with the interactive retention simulator:
```bash
streamlit run dashboard/app.py
```

---

## 10. Future Improvements

* **Predictive Churn Modelling**: Integrate a machine learning classification model (e.g. XGBoost) in the Streamlit application to calculate real-time individual churn probabilities.
* **Database Deployment**: Integrate PostgreSQL database connection strings for direct live query feeds inside the dashboard instead of local CSV flat-files.
* **A/B Testing Framework**: Embed a tracking log for the campaign simulator to record actual response rates of cashback offers and continuously refine reward costs.
