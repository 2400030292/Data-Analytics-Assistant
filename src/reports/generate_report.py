import streamlit as st
import pandas as pd
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
import io
import datetime

def create_pdf_report(df, filename="analytics_report.pdf"):
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=letter)
    styles = getSampleStyleSheet()
    
    # Custom styles
    title_style = styles['Heading1']
    title_style.alignment = 1 # Center
    heading_style = styles['Heading2']
    normal_style = styles['Normal']
    
    elements = []
    
    # Title
    elements.append(Paragraph("AI-Powered Data Analytics Report", title_style))
    elements.append(Spacer(1, 12))
    
    # Date
    elements.append(Paragraph(f"Generated on: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", normal_style))
    elements.append(Spacer(1, 24))
    
    # Dataset Overview
    elements.append(Paragraph("Dataset Overview", heading_style))
    elements.append(Paragraph(f"<b>Total Rows:</b> {df.shape[0]}", normal_style))
    elements.append(Paragraph(f"<b>Total Columns:</b> {df.shape[1]}", normal_style))
    elements.append(Paragraph(f"<b>Total Missing Values:</b> {df.isna().sum().sum()}", normal_style))
    elements.append(Spacer(1, 12))
    
    # Data Types
    elements.append(Paragraph("Column Data Types", heading_style))
    dtypes_df = pd.DataFrame(df.dtypes, columns=['Data Type']).reset_index()
    dtypes_df.rename(columns={'index': 'Column'}, inplace=True)
    dtypes_df['Data Type'] = dtypes_df['Data Type'].astype(str)
    
    data = [dtypes_df.columns.tolist()] + dtypes_df.values.tolist()
    table = Table(data)
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
        ('GRID', (0, 0), (-1, -1), 1, colors.black)
    ]))
    elements.append(table)
    elements.append(Spacer(1, 24))
    
    # Descriptive Statistics (Numeric only for simplicity)
    numeric_df = df.select_dtypes(include=['number'])
    if not numeric_df.empty:
        elements.append(Paragraph("Descriptive Statistics (Numeric)", heading_style))
        stats_df = numeric_df.describe().round(2).reset_index()
        
        # Limit columns to fit on page
        cols_to_include = stats_df.columns[:5] 
        stats_data = [cols_to_include.tolist()] + stats_df[cols_to_include].values.tolist()
        
        stats_table = Table(stats_data)
        stats_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.steelblue),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, -1), 8),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 8),
            ('BACKGROUND', (0, 1), (-1, -1), colors.aliceblue),
            ('GRID', (0, 0), (-1, -1), 0.5, colors.grey)
        ]))
        elements.append(stats_table)
    
    doc.build(elements)
    buffer.seek(0)
    return buffer

def render_report_page():
    st.markdown("<h2 class='sub-header'>6. Report Generation</h2>", unsafe_allow_html=True)
    
    if 'current_df' not in st.session_state:
        st.warning("Please upload a dataset first.")
        return

    df = st.session_state['current_df']
    
    st.write("Generate a downloadable PDF report summarizing your dataset's characteristics and descriptive statistics.")
    
    if st.button("Generate PDF Report"):
        with st.spinner("Generating report..."):
            try:
                pdf_buffer = create_pdf_report(df)
                
                st.success("Report generated successfully!")
                st.download_button(
                    label="📥 Download PDF Report",
                    data=pdf_buffer,
                    file_name="analytics_report.pdf",
                    mime="application/pdf"
                )
            except Exception as e:
                st.error(f"Error generating report: {e}")
