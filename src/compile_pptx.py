import os
import pandas as pd
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor

def build_presentation():
    pptx_dir = "reports"
    os.makedirs(pptx_dir, exist_ok=True)
    pptx_path = os.path.join(pptx_dir, "presentation.pptx")
    
    print(f"Compiling PowerPoint presentation to {pptx_path}...")
    
    # Load dataset for statistics
    df = pd.read_csv(os.path.join("data", "cleaned", "BankChurners_cleaned.csv"))
    total_cust = len(df)
    churn_cust = df['churn_flag'].sum()
    churn_rate = (churn_cust / total_cust) * 100
    total_revenue_lost = df[df['churn_flag'] == 1]['total_trans_amt'].sum()
    
    # Initialize Presentation
    prs = Presentation()
    
    # Set to widescreen (16:9)
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    
    # Layout 6 is blank slide layout (perfect for custom designs!)
    blank_layout = prs.slide_layouts[6]
    
    # Color palette
    NAVY = RGBColor(30, 27, 75)      # Hex #1E1B4B
    CHARCOAL = RGBColor(31, 41, 55)  # Hex #1F2937
    GREY = RGBColor(100, 116, 139)   # Hex #64748B
    ROSE = RGBColor(230, 57, 70)     # Hex #E63946
    BLUE = RGBColor(78, 168, 222)    # Hex #4EA8DE
    WHITE = RGBColor(255, 255, 255)
    
    # Helper: Add slide title
    def add_slide_header(slide, text):
        txBox = slide.shapes.add_textbox(Inches(0.75), Inches(0.5), Inches(11.833), Inches(0.8))
        tf = txBox.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = text
        p.font.name = 'Arial'
        p.font.size = Pt(32)
        p.font.bold = True
        p.font.color.rgb = NAVY
        return txBox
        
    # SLIDE 1: Title Slide (Dark Theme for wow factor!)
    slide1 = prs.slides.add_slide(blank_layout)
    
    # Add dark background shape
    bg = slide1.shapes.add_shape(
        1, # Rectangle type
        Inches(0), Inches(0), Inches(13.333), Inches(7.5)
    )
    bg.fill.solid()
    bg.fill.fore_color.rgb = NAVY
    bg.line.fill.background()
    
    # Title Text Box
    t_box = slide1.shapes.add_textbox(Inches(1.0), Inches(2.2), Inches(11.333), Inches(3.0))
    tf1 = t_box.text_frame
    tf1.word_wrap = True
    
    p1 = tf1.paragraphs[0]
    p1.text = "Credit Card Customer Churn"
    p1.font.name = 'Arial'
    p1.font.size = Pt(46)
    p1.font.bold = True
    p1.font.color.rgb = WHITE
    p1.alignment = PP_ALIGN.LEFT
    
    p2 = tf1.add_paragraph()
    p2.text = "Data-Driven Analysis & Retention Strategies"
    p2.font.name = 'Arial'
    p2.font.size = Pt(24)
    p2.font.color.rgb = BLUE
    p2.space_after = Pt(20)
    p2.alignment = PP_ALIGN.LEFT
    
    p3 = tf1.add_paragraph()
    p3.text = "Prepared for Executive Leadership • June 2026"
    p3.font.name = 'Arial'
    p3.font.size = Pt(14)
    p3.font.color.rgb = GREY
    p3.alignment = PP_ALIGN.LEFT
    
    # SLIDE 2: Business Goals & KPIs
    slide2 = prs.slides.add_slide(blank_layout)
    add_slide_header(slide2, "Business Problem & Baseline KPIs")
    
    # Left Content Box (Business Goals)
    left_box = slide2.shapes.add_textbox(Inches(0.75), Inches(1.5), Inches(5.5), Inches(5.0))
    tf_left = left_box.text_frame
    tf_left.word_wrap = True
    
    p = tf_left.paragraphs[0]
    p.text = "Project Objectives"
    p.font.size = Pt(20)
    p.font.bold = True
    p.font.color.rgb = NAVY
    p.space_after = Pt(12)
    
    goals = [
        "Identify leading indicators of customer attrition.",
        "Uncover customer value segments with the highest churn rates.",
        "Assess total lost revenue impact from customer churn.",
        "Deliver actionable retention strategies to mitigate risk."
    ]
    for goal in goals:
        p = tf_left.add_paragraph()
        p.text = "• " + goal
        p.font.size = Pt(15)
        p.font.color.rgb = CHARCOAL
        p.space_after = Pt(8)
        
    # Right Content Box (KPIs)
    right_box = slide2.shapes.add_textbox(Inches(6.8), Inches(1.5), Inches(5.8), Inches(5.0))
    tf_right = right_box.text_frame
    tf_right.word_wrap = True
    
    p = tf_right.paragraphs[0]
    p.text = "Baseline Portfolio Performance"
    p.font.size = Pt(20)
    p.font.bold = True
    p.font.color.rgb = NAVY
    p.space_after = Pt(12)
    
    kpis = [
        ("Total Account Base", f"{total_cust:,} Customers"),
        ("Baseline Churn Rate", f"{churn_rate:.2f}% (High Attrition)"),
        ("Total Revenue Lost", f"${total_revenue_lost:,.2f} at risk"),
        ("Industry Target Churn Rate", "< 10.00% (Strategic Goal)")
    ]
    for label, val in kpis:
        p = tf_right.add_paragraph()
        p.text = f"<b>{label}</b>: {val}"
        p.font.size = Pt(15)
        p.font.color.rgb = CHARCOAL
        p.space_after = Pt(8)
        
    # SLIDE 3: Demographic Insights
    slide3 = prs.slides.add_slide(blank_layout)
    add_slide_header(slide3, "Demographic Segmentation & Churn Risk")
    
    # Left Content Box (Text Summary)
    text_box = slide3.shapes.add_textbox(Inches(0.75), Inches(1.5), Inches(5.0), Inches(5.0))
    tf_text = text_box.text_frame
    tf_text.word_wrap = True
    
    p = tf_text.paragraphs[0]
    p.text = "Demographic Findings"
    p.font.size = Pt(20)
    p.font.bold = True
    p.font.color.rgb = NAVY
    p.space_after = Pt(12)
    
    insights = [
        "<b>Gender</b>: Females churn at a higher rate (17.36%) than Males (14.62%).",
        "<b>Income category</b>: Churn is slightly higher in Low Income (Less than $40K) and High Income ($120K+) brackets.",
        "<b>Card Category</b>: Platinum cardholders show a disproportionately high churn rate (25.00%), though Blue holds 93.1% of all churners.",
        "<b>Age</b>: Churn peaks in cohorts aged 50-59 (17.01%) and 60+ (17.52%)."
    ]
    for insight in insights:
        p = tf_text.add_paragraph()
        p.text = "• " + insight
        p.font.size = Pt(14)
        p.font.color.rgb = CHARCOAL
        p.space_after = Pt(10)
        
    # Right Content (Income group chart)
    income_chart_path = os.path.join("images", "07_churn_by_income_group.png")
    if os.path.exists(income_chart_path):
        slide3.shapes.add_picture(income_chart_path, Inches(6.25), Inches(1.5), Inches(6.3), Inches(4.8))
        
    # SLIDE 4: Behavioral Churn Drivers
    slide4 = prs.slides.add_slide(blank_layout)
    add_slide_header(slide4, "Core Behavioral Drivers of Churn")
    
    # Left Content Box
    text_box4 = slide4.shapes.add_textbox(Inches(0.75), Inches(1.5), Inches(5.0), Inches(5.0))
    tf_text4 = text_box4.text_frame
    tf_text4.word_wrap = True
    
    p = tf_text4.paragraphs[0]
    p.text = "Leading Behavioral Triggers"
    p.font.size = Pt(20)
    p.font.bold = True
    p.font.color.rgb = NAVY
    p.space_after = Pt(12)
    
    behaviors = [
        "<b>Inactivity months</b>: Churn rate spikes to 21.5% at 3 months inactive and 37.6% at 4 months inactive.",
        "<b>Contacts count</b>: High interaction indicates friction. Churn rate rises to 22.6% for 4 contacts, 33.5% for 5, and 100% for 6 contacts.",
        "<b>Low Product Holdings</b>: Customers holding only 1 product have a 25.60% churn rate, vs 10.50% for 6 products."
    ]
    for behavior in behaviors:
        p = tf_text4.add_paragraph()
        p.text = "• " + behavior
        p.font.size = Pt(14)
        p.font.color.rgb = CHARCOAL
        p.space_after = Pt(12)
        
    # Right Content (Contacts vs Churn chart)
    contacts_chart_path = os.path.join("images", "15_contacts_count_vs_churn.png")
    if os.path.exists(contacts_chart_path):
        slide4.shapes.add_picture(contacts_chart_path, Inches(6.25), Inches(1.5), Inches(6.3), Inches(4.8))
        
    # SLIDE 5: Retention Recommendations
    slide5 = prs.slides.add_slide(blank_layout)
    add_slide_header(slide5, "Targeted Customer Retention Recommendations")
    
    # Left Column (Recommendations)
    left_rec = slide5.shapes.add_textbox(Inches(0.75), Inches(1.5), Inches(5.6), Inches(5.0))
    tf_lrec = left_rec.text_frame
    tf_lrec.word_wrap = True
    
    p = tf_lrec.paragraphs[0]
    p.text = "High-Risk & Friction Cohorts"
    p.font.size = Pt(20)
    p.font.bold = True
    p.font.color.rgb = NAVY
    p.space_after = Pt(12)
    
    p = tf_lrec.add_paragraph()
    p.text = "<b>Action 1: Early Inactivity Warning Campaigns</b>"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = ROSE
    p = tf_lrec.add_paragraph()
    p.text = "Initiate targeted communications and fee-waivers as soon as a customer records 2 inactive months."
    p.font.size = Pt(14)
    p.font.color.rgb = CHARCOAL
    p.space_after = Pt(10)
    
    p = tf_lrec.add_paragraph()
    p.text = "<b>Action 2: Friction Support Interventions</b>"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = ROSE
    p = tf_lrec.add_paragraph()
    p.text = "Route customers with 3 support contacts to a high-priority support team for direct resolution."
    p.font.size = Pt(14)
    p.font.color.rgb = CHARCOAL
    
    # Right Column (Recommendations)
    right_rec = slide5.shapes.add_textbox(Inches(6.8), Inches(1.5), Inches(5.6), Inches(5.0))
    tf_rrec = right_rec.text_frame
    tf_rrec.word_wrap = True
    
    p = tf_rrec.paragraphs[0]
    p.text = "High-Value & Dormant Cohorts"
    p.font.size = Pt(20)
    p.font.bold = True
    p.font.color.rgb = NAVY
    p.space_after = Pt(12)
    
    p = tf_rrec.add_paragraph()
    p.text = "<b>Action 3: High-Value Retention Program</b>"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = BLUE
    p = tf_rrec.add_paragraph()
    p.text = "Deliver point-multiplier rewards and dedicated service lines for high-volume transactions."
    p.font.size = Pt(14)
    p.font.color.rgb = CHARCOAL
    p.space_after = Pt(10)
    
    p = tf_rrec.add_paragraph()
    p.text = "<b>Action 4: Cashback Incentives</b>"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = BLUE
    p = tf_rrec.add_paragraph()
    p.text = "Proactively target low-utilization accounts with localized cashback campaigns to boost card swipe frequency."
    p.font.size = Pt(14)
    p.font.color.rgb = CHARCOAL
    
    # SLIDE 6: Revenue Impact & ROI (Dark Theme Conclusion)
    slide6 = prs.slides.add_slide(blank_layout)
    bg6 = slide6.shapes.add_shape(
        1, Inches(0), Inches(0), Inches(13.333), Inches(7.5)
    )
    bg6.fill.solid()
    bg6.fill.fore_color.rgb = NAVY
    bg6.line.fill.background()
    
    c_box = slide6.shapes.add_textbox(Inches(1.0), Inches(1.5), Inches(11.333), Inches(4.5))
    tf6 = c_box.text_frame
    tf6.word_wrap = True
    
    p = tf6.paragraphs[0]
    p.text = "Revenue Impact & Estimated Campaign ROI"
    p.font.size = Pt(36)
    p.font.bold = True
    p.font.color.rgb = WHITE
    p.space_after = Pt(20)
    
    p = tf6.add_paragraph()
    p.text = f"• **Total Revenue currently lost to Churn**: ${total_revenue_lost:,.2f} in transactions volume."
    p.font.size = Pt(18)
    p.font.color.rgb = BLUE
    p.space_after = Pt(12)
    
    p = tf6.add_paragraph()
    p.text = "• **High-Risk Segment Target**: Retaining just 20% of high-risk customers will save ~320 accounts."
    p.font.size = Pt(18)
    p.font.color.rgb = BLUE
    p.space_after = Pt(12)
    
    p = tf6.add_paragraph()
    p.text = f"• **Potential Recovered Revenue**: Saving 320 accounts recovers over $1,000,000 in transaction volume."
    p.font.size = Pt(18)
    p.font.color.rgb = BLUE
    p.space_after = Pt(24)
    
    p = tf6.add_paragraph()
    p.text = "Proactive retention campaigns represent a high-ROI strategy to secure portfolio profitability."
    p.font.size = Pt(20)
    p.font.bold = True
    p.font.color.rgb = WHITE
    
    # Save Presentation
    prs.save(pptx_path)
    print("PowerPoint presentation compiled successfully!")

if __name__ == "__main__":
    build_presentation()
