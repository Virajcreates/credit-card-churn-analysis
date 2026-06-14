import os
import pandas as pd
import numpy as np
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go

# Set Page Config
st.set_page_config(
    page_title="Executive Churn Dashboard",
    page_icon="💳",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom Premium Glassmorphic Styles
custom_css = """
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }
    
    /* Background and containers */
    .stApp {
        background: linear-gradient(135deg, #0f172a 0%, #1e1b4b 100%);
        color: #f1f5f9;
    }
    
    /* Custom KPI Cards */
    .kpi-container {
        display: flex;
        justify-content: space-between;
        gap: 1.5rem;
        margin-bottom: 2rem;
        flex-wrap: wrap;
    }
    
    .kpi-card {
        background: rgba(30, 41, 59, 0.45);
        backdrop-filter: blur(12px);
        -webkit-backdrop-filter: blur(12px);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 16px;
        padding: 1.5rem;
        flex: 1;
        min-width: 200px;
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
        transition: transform 0.3s ease, border-color 0.3s ease;
    }
    
    .kpi-card:hover {
        transform: translateY(-5px);
        border-color: rgba(99, 102, 241, 0.4);
    }
    
    .kpi-title {
        font-size: 0.85rem;
        color: #94a3b8;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.075em;
        margin-bottom: 0.5rem;
    }
    
    .kpi-value {
        font-size: 2.2rem;
        font-weight: 700;
        color: #f8fafc;
        line-height: 1;
    }
    
    .kpi-value.active { color: #38bdf8; }
    .kpi-value.churned { color: #f43f5e; }
    .kpi-value.rate { color: #fbbf24; }
    .kpi-value.revenue { color: #34d399; }
    
    .kpi-subtext {
        font-size: 0.8rem;
        color: #64748b;
        margin-top: 0.5rem;
        display: flex;
        align-items: center;
        gap: 0.25rem;
    }
    
    /* Tab Design */
    .stTabs [data-baseweb="tab-list"] {
        gap: 24px;
        background-color: transparent;
    }
    
    .stTabs [data-baseweb="tab"] {
        height: 50px;
        white-space: pre-wrap;
        background-color: rgba(30, 41, 59, 0.3);
        border: 1px solid rgba(255, 255, 255, 0.05);
        border-radius: 8px;
        color: #94a3b8;
        font-weight: 600;
        padding: 0px 24px;
        transition: all 0.3s ease;
    }
    
    .stTabs [data-baseweb="tab"]:hover {
        color: #38bdf8;
        border-color: rgba(56, 189, 248, 0.4);
        background-color: rgba(56, 189, 248, 0.05);
    }
    
    .stTabs [aria-selected="true"] {
        background-color: rgba(99, 102, 241, 0.15) !important;
        border-color: rgba(99, 102, 241, 0.5) !important;
        color: #a5b4fc !important;
    }
</style>
"""
st.markdown(custom_css, unsafe_allow_html=True)

# Load Cleaned Data
@st.cache_data
def get_data():
    csv_path = "data/cleaned/BankChurners_cleaned.csv"
    if not os.path.exists(csv_path):
        # Fallback if executing from streamlit root
        csv_path = "../" + csv_path
    df = pd.read_csv(csv_path)
    # Ensure correct categories order
    if 'age_group' in df.columns:
        df['age_group'] = pd.Categorical(df['age_group'], categories=['<30', '30-39', '40-49', '50-59', '60+'], ordered=True)
    if 'income_group' in df.columns:
        df['income_group'] = pd.Categorical(df['income_group'], categories=['Less than $40K', '$40K - $60K', '$60K - $80K', '$80K - $120K', '$120K+', 'Unknown'], ordered=True)
    if 'customer_value_segment' in df.columns:
        df['customer_value_segment'] = pd.Categorical(df['customer_value_segment'], categories=['High Value', 'Medium Value', 'Low Value'], ordered=True)
    if 'risk_category' in df.columns:
        df['risk_category'] = pd.Categorical(df['risk_category'], categories=['High Risk', 'Medium Risk', 'Low Risk'], ordered=True)
    return df

df = get_data()

# Sidebar Filters
st.sidebar.markdown("<h2 style='color:#a5b4fc; font-weight:700;'>Dashboard Filters</h2>", unsafe_allow_html=True)

gender_filter = st.sidebar.multiselect(
    "Select Gender:",
    options=df['gender'].unique(),
    default=df['gender'].unique()
)

income_filter = st.sidebar.multiselect(
    "Select Income Group:",
    options=df['income_group'].cat.categories,
    default=df['income_group'].cat.categories
)

card_filter = st.sidebar.multiselect(
    "Select Card Category:",
    options=df['card_category'].unique(),
    default=df['card_category'].unique()
)

# Apply Filters
filtered_df = df[
    (df['gender'].isin(gender_filter)) &
    (df['income_group'].isin(income_filter)) &
    (df['card_category'].isin(card_filter))
]

# Title
st.markdown("<h1 style='color:#f8fafc; font-weight:700; margin-bottom: 0px;'>Credit Card Customer Attrition Portal</h1>", unsafe_allow_html=True)
st.markdown("<p style='color:#94a3b8; font-size:1.1rem; margin-top: 5px; margin-bottom: 25px;'>Executive decision support dashboard for customer churn analysis & retention strategies</p>", unsafe_allow_html=True)

# Tabs Navigation
tab1, tab2, tab3, tab4 = st.tabs([
    "📊 Executive Summary", 
    "👥 Customer Segmentation", 
    "🎯 Churn Drivers", 
    "💡 Retention Opportunities"
])

# Plotly theme setups
plotly_dark_layout = dict(
    paper_bgcolor='rgba(0,0,0,0)',
    plot_bgcolor='rgba(0,0,0,0)',
    font_color='#94a3b8',
    title_font_color='#f8fafc',
    legend_title_font_color='#f8fafc',
    margin=dict(t=50, b=30, l=40, r=40),
    xaxis=dict(gridcolor='rgba(255,255,255,0.05)', zerolinecolor='rgba(255,255,255,0.05)'),
    yaxis=dict(gridcolor='rgba(255,255,255,0.05)', zerolinecolor='rgba(255,255,255,0.05)')
)

# ==========================================
# TAB 1: EXECUTIVE SUMMARY
# ==========================================
with tab1:
    # 1. KPI Cards Row
    total_cust = len(filtered_df)
    churn_cust = filtered_df['churn_flag'].sum()
    active_cust = total_cust - churn_cust
    churn_rate = (churn_cust / total_cust * 100) if total_cust > 0 else 0.0
    
    total_revenue = filtered_df['total_trans_amt'].sum()
    revenue_at_risk = filtered_df[filtered_df['churn_flag'] == 1]['total_trans_amt'].sum()
    
    kpi_html = f"""
    <div class="kpi-container">
        <div class="kpi-card">
            <div class="kpi-title">Total Customers</div>
            <div class="kpi-value">{total_cust:,}</div>
            <div class="kpi-subtext">Filtered count</div>
        </div>
        <div class="kpi-card">
            <div class="kpi-title">Active Customers</div>
            <div class="kpi-value active">{active_cust:,}</div>
            <div class="kpi-subtext">Retained segment</div>
        </div>
        <div class="kpi-card">
            <div class="kpi-title">Churned Customers</div>
            <div class="kpi-value churned">{churn_cust:,}</div>
            <div class="kpi-subtext">Attrition segment</div>
        </div>
        <div class="kpi-card">
            <div class="kpi-title">Churn Rate</div>
            <div class="kpi-value rate">{churn_rate:.2f}%</div>
            <div class="kpi-subtext">Baseline: 16.07%</div>
        </div>
        <div class="kpi-card">
            <div class="kpi-title">Total Revenue</div>
            <div class="kpi-value revenue">${total_revenue:,.2f}</div>
            <div class="kpi-subtext">Transact Volume</div>
        </div>
        <div class="kpi-card">
            <div class="kpi-title">Revenue at Risk</div>
            <div class="kpi-value churned">${revenue_at_risk:,.2f}</div>
            <div class="kpi-subtext">Lost from churn</div>
        </div>
    </div>
    """
    st.markdown(kpi_html, unsafe_allow_html=True)
    
    # 2. Main charts
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("<h3 style='color:#f8fafc; font-size:1.25rem;'>Churn Distribution Overview</h3>", unsafe_allow_html=True)
        # Donut Chart for Customer status
        fig_donut = go.Figure(data=[go.Pie(
            labels=['Active Customers', 'Churned Customers'],
            values=[active_cust, churn_cust],
            hole=.5,
            marker_colors=['#4EA8DE', '#E63946']
        )])
        fig_donut.update_layout(plotly_dark_layout)
        fig_donut.update_layout(margin=dict(t=10, b=10, l=10, r=10), showlegend=True)
        st.plotly_chart(fig_donut, use_container_width=True)
        
    with col2:
        st.markdown("<h3 style='color:#f8fafc; font-size:1.25rem;'>Transactions Volume (Active vs Churned)</h3>", unsafe_allow_html=True)
        # Bar chart comparison
        fig_rev = go.Figure(data=[
            go.Bar(name='Active Customers', x=['Transaction volume'], y=[total_revenue - revenue_at_risk], marker_color='#4EA8DE'),
            go.Bar(name='Churned Customers', x=['Transaction volume'], y=[revenue_at_risk], marker_color='#E63946')
        ])
        fig_rev.update_layout(barmode='stack')
        fig_rev.update_layout(plotly_dark_layout)
        fig_rev.update_layout(margin=dict(t=20, b=20, l=20, r=20))
        st.plotly_chart(fig_rev, use_container_width=True)

# ==========================================
# TAB 2: CUSTOMER SEGMENTATION
# ==========================================
with tab2:
    st.markdown("<h3 style='color:#f8fafc; font-size:1.4rem; margin-bottom: 20px;'>Demographics Segmentation & Churn Vulnerability</h3>", unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Age Group Churn Analysis
        age_group_df = filtered_df.groupby(['age_group', 'attrition_flag']).size().reset_index(name='count')
        fig_age = px.bar(
            age_group_df, x='age_group', y='count', color='attrition_flag',
            color_discrete_map={'Existing Customer': '#4EA8DE', 'Attrited Customer': '#E63946'},
            barmode='group', title="Customer Distribution by Age Group & Churn Status"
        )
        fig_age.update_layout(plotly_dark_layout)
        st.plotly_chart(fig_age, use_container_width=True)
        
        # Gender Churn Analysis
        gender_df = filtered_df.groupby(['gender', 'attrition_flag']).size().reset_index(name='count')
        fig_gender = px.bar(
            gender_df, x='gender', y='count', color='attrition_flag',
            color_discrete_map={'Existing Customer': '#4EA8DE', 'Attrited Customer': '#E63946'},
            barmode='group', title="Customer Distribution by Gender & Churn Status"
        )
        fig_gender.update_layout(plotly_dark_layout)
        st.plotly_chart(fig_gender, use_container_width=True)

    with col2:
        # Income Category Churn Analysis
        income_df = filtered_df.groupby(['income_group', 'attrition_flag']).size().reset_index(name='count')
        fig_income = px.bar(
            income_df, x='income_group', y='count', color='attrition_flag',
            color_discrete_map={'Existing Customer': '#4EA8DE', 'Attrited Customer': '#E63946'},
            barmode='group', title="Customer Distribution by Income Group & Churn Status"
        )
        fig_income.update_layout(plotly_dark_layout)
        st.plotly_chart(fig_income, use_container_width=True)
        
        # Card Category Churn Analysis
        card_df = filtered_df.groupby(['card_category', 'attrition_flag']).size().reset_index(name='count')
        fig_card = px.bar(
            card_df, x='card_category', y='count', color='attrition_flag',
            color_discrete_map={'Existing Customer': '#4EA8DE', 'Attrited Customer': '#E63946'},
            barmode='group', title="Customer Distribution by Card Category & Churn Status"
        )
        fig_card.update_layout(plotly_dark_layout)
        st.plotly_chart(fig_card, use_container_width=True)

# ==========================================
# TAB 3: CHURN DRIVERS
# ==========================================
with tab3:
    st.markdown("<h3 style='color:#f8fafc; font-size:1.4rem; margin-bottom: 20px;'>Behavioral Signals & Attrition Triggers</h3>", unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        # 1. Inactivity vs Churn Rate
        inactivity_summary = filtered_df.groupby('months_inactive_12_mon').agg(
            total=('clientnum', 'count'),
            churned=('churn_flag', 'sum')
        ).reset_index()
        inactivity_summary['churn_rate'] = (inactivity_summary['churned'] / inactivity_summary['total'] * 100).round(2)
        
        fig_inactivity = px.bar(
            inactivity_summary, x='months_inactive_12_mon', y='churn_rate',
            labels={'months_inactive_12_mon': 'Months Inactive (Past 12m)', 'churn_rate': 'Churn Rate %'},
            title="Churn Rate % by Inactivity Months",
            color_discrete_sequence=['#E63946']
        )
        fig_inactivity.update_layout(plotly_dark_layout)
        st.plotly_chart(fig_inactivity, use_container_width=True)
        
        # 2. Transaction count vs Churn
        fig_trans = px.box(
            filtered_df, x='attrition_flag', y='total_trans_ct',
            color='attrition_flag',
            color_discrete_map={'Existing Customer': '#4EA8DE', 'Attrited Customer': '#E63946'},
            title="Transaction Volume (Counts) vs Churn Status",
            labels={'attrition_flag': 'Customer Status', 'total_trans_ct': 'Total Transactions Count'}
        )
        fig_trans.update_layout(plotly_dark_layout)
        st.plotly_chart(fig_trans, use_container_width=True)

    with col2:
        # 3. Credit limit vs Churn
        fig_credit = px.histogram(
            filtered_df, x='credit_limit', color='attrition_flag',
            color_discrete_map={'Existing Customer': '#4EA8DE', 'Attrited Customer': '#E63946'},
            barmode='overlay', marginal='box',
            title="Credit Limit Distribution vs Churn Status",
            labels={'credit_limit': 'Credit Limit', 'attrition_flag': 'Customer Status'}
        )
        fig_credit.update_layout(plotly_dark_layout)
        st.plotly_chart(fig_credit, use_container_width=True)
        
        # 4. Utilization ratio vs Churn
        fig_util = px.box(
            filtered_df, x='attrition_flag', y='avg_utilization_ratio',
            color='attrition_flag',
            color_discrete_map={'Existing Customer': '#4EA8DE', 'Attrited Customer': '#E63946'},
            title="Average Credit Utilization Ratio vs Churn Status",
            labels={'attrition_flag': 'Customer Status', 'avg_utilization_ratio': 'Utilization Ratio'}
        )
        fig_util.update_layout(plotly_dark_layout)
        st.plotly_chart(fig_util, use_container_width=True)

# ==========================================
# TAB 4: RETENTION OPPORTUNITIES
# ==========================================
with tab4:
    st.markdown("<h3 style='color:#f8fafc; font-size:1.4rem; margin-bottom: 5px;'>Actionable Interventions & Churn Simulation</h3>", unsafe_allow_html=True)
    st.markdown("<p style='color:#94a3b8; font-size:0.95rem; margin-bottom: 25px;'>Analyze customers currently in the high-risk bracket and test the financial viability of retention campaigns.</p>", unsafe_allow_html=True)
    
    # Define high risk cohort
    high_risk_cohort = df[
        (df['months_inactive_12_mon'] >= 3) | 
        (df['contacts_count_12_mon'] >= 4) & 
        (df['churn_flag'] == 0) # Active customers at high risk
    ]
    
    risk_total_revenue = high_risk_cohort['total_trans_amt'].sum()
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.markdown("<div style='background:rgba(30, 41, 59, 0.3); padding:20px; border-radius:12px; border: 1px solid rgba(255,255,255,0.05);'>", unsafe_allow_html=True)
        st.markdown("<h4 style='color:#a5b4fc; margin-top:0px;'>Interactive Retention Simulator</h4>", unsafe_allow_html=True)
        
        st.markdown("<p style='font-size:0.85rem; color:#94a3b8;'>Simulate launching a proactive retention campaign targeting high-risk cohorts.</p>", unsafe_allow_html=True)
        
        # User sliders for simulation
        target_pct = st.slider(
            "Campaign Reach (% of High Risk Cohort):",
            min_value=10, max_value=100, value=50, step=5
        )
        
        success_rate = st.slider(
            "Assumed Success Rate (% Retained):",
            min_value=5, max_value=100, value=30, step=5
        )
        
        incentive_cost = st.number_input(
            "Average Reward/Incentive Cost ($ per Customer):",
            min_value=5, max_value=200, value=50, step=5
        )
        
        # Calculations
        targeted_cust = int(len(high_risk_cohort) * (target_pct / 100))
        saved_cust = int(targeted_cust * (success_rate / 100))
        
        campaign_cost = targeted_cust * incentive_cost
        # Average revenue of a high risk customer
        avg_rev = high_risk_cohort['total_trans_amt'].mean()
        saved_revenue = saved_cust * avg_rev
        net_roi = saved_revenue - campaign_cost
        
        st.markdown("<hr style='border-color:rgba(255,255,255,0.05);'>", unsafe_allow_html=True)
        st.markdown(f"**High-Risk Cohort Size**: {len(high_risk_cohort):,} active customers")
        st.markdown(f"**Total Revenue at Risk**: ${risk_total_revenue:,.2f}")
        st.markdown(f"**Customers Targeted**: {targeted_cust:,}")
        st.markdown(f"**Estimated Saved Customers**: {saved_cust:,}")
        st.markdown(f"**Campaign Cost**: ${campaign_cost:,.2f}")
        st.markdown(f"**Estimated Saved Revenue**: ${saved_revenue:,.2f}")
        
        if net_roi > 0:
            st.markdown(f"**Net Simulated ROI**: <span style='color:#34d399; font-weight:700;'>${net_roi:,.2f}</span>", unsafe_allow_html=True)
        else:
            st.markdown(f"**Net Simulated ROI**: <span style='color:#f43f5e; font-weight:700;'>${net_roi:,.2f}</span>", unsafe_allow_html=True)
            
        st.markdown("</div>", unsafe_allow_html=True)
        
    with col2:
        st.markdown("<h4 style='color:#f8fafc; margin-top:0px;'>High-Risk Customer Directory (Top 10 at Risk)</h4>", unsafe_allow_html=True)
        
        # Order high risk by risk factors: higher inactivity and higher contacts count
        high_risk_display = high_risk_cohort.sort_values(
            by=['months_inactive_12_mon', 'contacts_count_12_mon'], 
            ascending=[False, False]
        )[['clientnum', 'customer_age', 'gender', 'card_category', 'months_inactive_12_mon', 'contacts_count_12_mon', 'total_trans_amt']].head(10)
        
        # Format columns
        high_risk_display.columns = ['Client Num', 'Age', 'Gender', 'Card Category', 'Months Inactive', 'Bank Contacts', 'Trans Amount ($)']
        
        st.dataframe(
            high_risk_display.style.format({
                'Trans Amount ($)': '${:,.2f}'
            }),
            use_container_width=True,
            hide_index=True
        )
        
        st.markdown("<h4 style='color:#f8fafc; margin-top:20px;'>Recommended Retention Strategies</h4>", unsafe_allow_html=True)
        st.markdown("""
        * **Low Activity Segment** (Target: Customers with < 35 transactions & high inactivity):
          * *Action*: Trigger push campaigns with targeted cashback offers on local spend (groceries, utilities). 
          * *Reward*: Spend $100 and get $10 cashback for next 3 months.
        * **High Value Segment** (Target: Gold & Platinum card holders with increasing inactivity):
          * *Action*: Dedicated premium support outreach, fee waivers, loyalty point multiplier campaigns.
          * *Reward*: Multiplier rewards points on holiday & travel bookings.
        * **High Friction Segment** (Target: Customers contacting the bank >= 4 times):
          * *Action*: Dedicated case management follow-up to resolve outstanding support tickets.
        """)
