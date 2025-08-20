#!/usr/bin/env python3
"""
Demo script for the Intelligent Report Generator Streamlit App

This script provides sample data and instructions for testing the application.
"""

import streamlit as st
import pandas as pd
import os
import io

def main():
    st.title("🚀 Intelligent Report Generator - Demo Setup")
    
    st.markdown("""
    ## Welcome to the Intelligent Report Generator!
    
    This Streamlit application provides intelligent data analysis, document Q&A, 
    summarization, and custom report generation capabilities.
    """)
    
    # Sample CSV data
    sample_csv = """Name,Department,Salary,Experience
John Doe,Engineering,75000,5
Jane Smith,Marketing,65000,3
Bob Johnson,Engineering,80000,7
Alice Brown,HR,55000,2
Charlie Wilson,Engineering,90000,10
Diana Davis,Marketing,70000,4
Eve Miller,HR,60000,3
Frank Garcia,Engineering,85000,8"""
    
    st.subheader("📊 Sample Data for Testing")
    st.markdown("""
    Use this sample CSV data to test the analysis features:
    """)
    
    # Display sample data
    df = pd.read_csv(io.StringIO(sample_csv))
    st.dataframe(df, use_container_width=True)
    
    # Copy button for sample data
    if st.button("📋 Copy Sample CSV Data"):
        st.session_state.sample_csv_data = sample_csv
        st.success("Sample CSV data copied! You can now paste it in the CSV Data section.")
    
    # Sample text document
    sample_doc = """Q4 Financial Report - Annual Summary

Executive Summary:
The fourth quarter of 2024 demonstrated strong performance across all key business metrics, with revenue growth exceeding projections and operational efficiency improvements driving margin expansion.

Financial Performance:
Revenue for Q4 reached $128.5 million, representing a 12% increase year-over-year and exceeding analyst expectations by 3.2%. This growth was driven by strong demand in our core product lines and successful expansion into new market segments.

Gross margin improved to 58.3% from 55.7% in the previous year, reflecting successful implementation of operational efficiencies and a strategic shift toward higher-margin product offerings. Operating expenses increased by 7% to $48.2 million, primarily due to expanded investments in research and development.

Net income for the quarter reached $18.7 million, representing a 15% increase from the same quarter last year. This performance was supported by strong revenue growth and margin expansion, partially offset by increased R&D investments.

Strategic Initiatives:
The company continued to invest heavily in artificial intelligence and machine learning capabilities, with R&D spending increasing by 15% year-over-year. These investments are expected to drive future growth and maintain our competitive position in the market.

International expansion efforts showed promising results, with emerging markets contributing 20% of new revenue growth. Supply chain optimization initiatives are projected to improve gross margins by 1-2 percentage points in the coming year.

Risk Factors:
Several risk factors remain relevant for the business outlook. Market volatility and currency fluctuations present ongoing risks to international operations. Regulatory compliance remains challenging as new environmental standards are set to take effect next quarter.

Supply chain disruptions continue from last year, with semiconductor shortages affecting production timelines. Cybersecurity threats have increased by 27% year-over-year according to our internal monitoring systems.

Outlook:
Management forecasts 8-10% revenue growth for the upcoming fiscal year, supported by strong product pipeline and expanding market opportunities. The company maintains a strong financial position with $342 million in cash and short-term investments.

The board has approved a new $50 million share repurchase program effective next quarter, signaling confidence in the company's future prospects and commitment to shareholder value creation."""
    
    st.subheader("📄 Sample Document for Q&A and Summaries")
    st.markdown("""
    Use this sample financial report to test the Q&A and summary features:
    """)
    
    # Display sample document
    with st.expander("📖 Sample Financial Report", expanded=False):
        st.text(sample_doc)
    
    # Copy button for sample document
    if st.button("📋 Copy Sample Document"):
        st.session_state.sample_document = sample_doc
        st.success("Sample document copied! You can now use it for testing Q&A and summaries.")
    
    st.subheader("🚀 How to Run the Application")
    st.markdown("""
    1. **Install dependencies**: `pip install -r requirements.txt`
    2. **Run the app**: `streamlit run app.py`
    3. **Open browser**: Navigate to the URL shown in the terminal
    4. **Start testing**: Use the sample data above to explore features
    """)
    
    st.subheader("🔧 Testing Checklist")
    st.markdown("""
    - [ ] **Data Analysis**: Test CSV analysis with sample data
    - [ ] **File Upload**: Upload the sample document
    - [ ] **Q&A System**: Ask questions about the financial report
    - [ ] **Summaries**: Generate summaries in different styles
    - [ ] **Reports**: Create custom reports with multiple sections
    - [ ] **API Integration**: Configure API endpoints (when available)
    """)
    
    st.subheader("💡 Tips for Best Experience")
    st.markdown("""
    - Use the sample data provided above for initial testing
    - Explore all four tabs to understand the full functionality
    - Try different analysis operations and visualization options
    - Test the Q&A system with various question types
    - Experiment with different summary styles and report formats
    """)
    
    # Footer
    st.markdown("---")
    st.markdown("**Intelligent Report Generator v1.0** - Built with Streamlit")
    st.markdown("© 2025 Magic Loops")

if __name__ == "__main__":
    main()
