import os
import pandas as pd
import hashlib

# Monkeypatch hashlib.md5 to work with ReportLab under Python 3.8 Windows environments
_orig_md5 = hashlib.md5
def _new_md5(string=b'', **kwargs):
    if 'usedforsecurity' in kwargs:
        kwargs.pop('usedforsecurity')
    return _orig_md5(string, **kwargs)
hashlib.md5 = _new_md5

from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image as RLImage, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import inch

def build_pdf():
    pdf_dir = "reports"
    os.makedirs(pdf_dir, exist_ok=True)
    pdf_path = os.path.join(pdf_dir, "executive_summary.pdf")
    
    print(f"Compiling PDF report to {pdf_path}...")
    
    # Load dataset to extract some quick KPIs
    df = pd.read_csv(os.path.join("data", "cleaned", "BankChurners_cleaned.csv"))
    total_cust = len(df)
    churn_cust = df['churn_flag'].sum()
    churn_rate = (churn_cust / total_cust) * 100
    active_cust = total_cust - churn_cust
    avg_credit = df['credit_limit'].mean()
    avg_trans_amt = df['total_trans_amt'].mean()
    total_revenue_lost = df[df['churn_flag'] == 1]['total_trans_amt'].sum()
    
    # Setup document
    doc = SimpleDocTemplate(
        pdf_path,
        pagesize=letter,
        rightMargin=54, leftMargin=54,
        topMargin=54, bottomMargin=54
    )
    
    styles = getSampleStyleSheet()
    
    # Custom styles
    title_style = ParagraphStyle(
        'DocTitle',
        parent=styles['Heading1'],
        fontName='Helvetica-Bold',
        fontSize=24,
        leading=28,
        textColor=colors.HexColor('#1E1B4B'), # Dark Navy
        spaceAfter=15
    )
    
    subtitle_style = ParagraphStyle(
        'DocSubtitle',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=12,
        leading=16,
        textColor=colors.HexColor('#4B5563'),
        spaceAfter=30
    )
    
    h1_style = ParagraphStyle(
        'Heading1Custom',
        parent=styles['Heading2'],
        fontName='Helvetica-Bold',
        fontSize=16,
        leading=20,
        textColor=colors.HexColor('#1E1B4B'),
        spaceBefore=15,
        spaceAfter=10,
        keepWithNext=True
    )
    
    body_style = ParagraphStyle(
        'BodyCustom',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=10.5,
        leading=15,
        textColor=colors.HexColor('#1F2937'),
        spaceAfter=10
    )
    
    bullet_style = ParagraphStyle(
        'BulletCustom',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=10,
        leading=14,
        leftIndent=15,
        firstLineIndent=-10,
        textColor=colors.HexColor('#1F2937'),
        spaceAfter=6
    )
    
    story = []
    
    # Cover / Header
    story.append(Paragraph("Credit Card Customer Churn Analysis", title_style))
    story.append(Paragraph("<b>Executive Summary & Customer Retention Strategy</b><br/>"
                           "Prepared by: Analytics & Retention Strategy Team<br/>"
                           "Date: June 2026", subtitle_style))
    story.append(Spacer(1, 10))
    
    # Section 1: Business Problem
    story.append(Paragraph("1. Business Problem & Project Context", h1_style))
    story.append(Paragraph(
        "A premier credit card company is experiencing a significant customer attrition rate (churn), leading to lost transactional volume, "
        "inflated customer acquisition costs (CAC), and eroded customer lifetime value (LTV). The primary objective of this analysis is to "
        "identify the root causes of customer attrition, isolate high-risk user segments, and outline data-driven retention strategies "
        "to improve customer retention and retrieve revenue at risk.",
        body_style
    ))
    
    # KPI Table
    kpi_data = [
        [Paragraph("<b>Baseline Metric</b>", body_style), Paragraph("<b>Value</b>", body_style), Paragraph("<b>Strategic Insight</b>", body_style)],
        [Paragraph("Total Customer Base", body_style), Paragraph(f"{total_cust:,}", body_style), Paragraph("Total cohort evaluated", body_style)],
        [Paragraph("Active Customers", body_style), Paragraph(f"{active_cust:,}", body_style), Paragraph("Currently engaged base", body_style)],
        [Paragraph("Churned Customers", body_style), Paragraph(f"{churn_cust:,}", body_style), Paragraph(f"Attrition cohort", body_style)],
        [Paragraph("Overall Churn Rate", body_style), Paragraph(f"<b>{churn_rate:.2f}%</b>", body_style), Paragraph("Target reduction is < 10%", body_style)],
        [Paragraph("Average Credit Limit", body_style), Paragraph(f"${avg_credit:,.2f}", body_style), Paragraph("Credit exposure baseline", body_style)],
        [Paragraph("Total Revenue Lost", body_style), Paragraph(f"<b>${total_revenue_lost:,.2f}</b>", body_style), Paragraph("Financial leakage from churn", body_style)]
    ]
    
    t = Table(kpi_data, colWidths=[2.0*inch, 1.5*inch, 3.5*inch])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (2,0), colors.HexColor('#E0E7FF')),
        ('ALIGN', (0,0), (-1,-1), 'LEFT'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 6),
        ('TOPPADDING', (0,0), (-1,-1), 6),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#CBD5E1')),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
    ]))
    story.append(t)
    story.append(Spacer(1, 15))
    
    # Section 2: Churn Drivers
    story.append(Paragraph("2. Core Churn Drivers & Behavioral Signals", h1_style))
    story.append(Paragraph(
        "Through extensive data analysis and statistical testing, we isolated three critical triggers for customer churn:",
        body_style
    ))
    story.append(Paragraph("• <b>Inactivity Thresholds</b>: Customers who are inactive for 3 or more months in a 12-month period show an attrition rate of 21.5%, rising to nearly 30% for 4 months of inactivity. pro-active intervention is crucial before a customer hits month 3.", bullet_style))
    story.append(Paragraph("• <b>Contact Frequency (Service Friction)</b>: Customer contacts count is a major churn predictor. Customers with 3 contacts show a 20.1% churn rate, rising to 33.5% at 5 contacts, and 100% at 6 contacts. Frequent support issues indicate friction.", bullet_style))
    story.append(Paragraph("• <b>Transaction Count Drop</b>: Churned customers average 44.9 transactions per year compared to active customers who average 68.6 transactions. Declining card utilization is a leading indicator of churn.", bullet_style))
    
    story.append(PageBreak())
    
    # Section 3: Visual Insights
    story.append(Paragraph("3. Core Visual Insights", h1_style))
    story.append(Paragraph(
        "Below are selected visualizations from the exploratory analysis highlighting key behavioral patterns.",
        body_style
    ))
    
    # Embed Images
    # We will embed the correlation heatmap and transaction amount boxplot
    heatmap_path = os.path.join("images", "12_correlation_heatmap.png")
    boxplot_path = os.path.join("images", "13_transaction_amount_vs_churn.png")
    
    img_data = []
    if os.path.exists(heatmap_path) and os.path.exists(boxplot_path):
        h_img = RLImage(heatmap_path, width=3.3*inch, height=2.8*inch)
        b_img = RLImage(boxplot_path, width=3.3*inch, height=2.8*inch)
        img_data = [[h_img, b_img]]
        
        img_table = Table(img_data, colWidths=[3.5*inch, 3.5*inch])
        img_table.setStyle(TableStyle([
            ('ALIGN', (0,0), (-1,-1), 'CENTER'),
            ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
            ('BOTTOMPADDING', (0,0), (-1,-1), 10),
        ]))
        story.append(img_table)
    else:
        story.append(Paragraph("<i>[Charts not found; run generate_charts.py to generate images]</i>", body_style))
        
    story.append(Spacer(1, 15))
    
    # Section 4: Customer Segmentation & Retention Action Plan
    story.append(Paragraph("4. Customer Segmentation & Retention Strategy", h1_style))
    story.append(Paragraph(
        "To maximize retention ROI, we segment customers and propose targeted campaigns:",
        body_style
    ))
    
    segment_data = [
        [Paragraph("<b>Customer Segment</b>", body_style), Paragraph("<b>Target Profile</b>", body_style), Paragraph("<b>Actionable Retention Strategy</b>", body_style)],
        [Paragraph("High-Risk / Low Activity", body_style), Paragraph("Inactive >= 3 months, transactions dropping", body_style), Paragraph("Cashback incentive campaigns. Send targeted messages when inactivity hits 2 months.", body_style)],
        [Paragraph("High-Value Customers", body_style), Paragraph("Top 20% by spend volume (Gold/Platinum card holders)", body_style), Paragraph("Premium reward point multiplier campaigns, dedicated account support, fee waivers.", body_style)],
        [Paragraph("High Support Friction", body_style), Paragraph("Contacts count >= 4", body_style), Paragraph("Proactive support manager outreach. Expedite outstanding tickets and offer customer service rewards.", body_style)]
    ]
    
    segment_table = Table(segment_data, colWidths=[1.8*inch, 2.2*inch, 3.0*inch])
    segment_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#F1F5F9')),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#CBD5E1')),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 8),
        ('TOPPADDING', (0,0), (-1,-1), 8),
    ]))
    story.append(segment_table)
    
    # Build document
    doc.build(story)
    print("PDF compilation completed successfully!")

if __name__ == "__main__":
    build_pdf()
