import streamlit as st
import pandas as pd
import requests
import io
import base64
from datetime import datetime
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import json
import os

# Helper functions - moved to top to avoid NameError
def simulate_analysis(operations):
    """Simulate analysis results based on operations"""
    results = []
    
    for op in operations:
        if op['type'] == 'describe':
            # Mock descriptive statistics
            data = pd.DataFrame({
                'Statistic': ['count', 'mean', 'std', 'min', '25%', '50%', '75%', 'max'],
                'Revenue': [150.0, 5249.34, 2888.75, 1000.00, 3000.00, 5000.00, 7000.00, 10000.00],
                'Units': [150.0, 523.47, 288.88, 100.00, 300.00, 500.00, 700.00, 1000.00],
                'Cost': [150.0, 3149.60, 1733.25, 600.00, 1800.00, 3000.00, 4200.00, 6000.00]
            })
            results.append({'type': 'describe', 'data': data})
            
        elif op['type'] == 'sum' and op['column']:
            results.append({
                'type': 'sum',
                'column': op['column'],
                'value': 787401.00
            })
            
        elif op['type'] == 'groupby' and op['groupby'] and op['agg_column']:
            groupby_cols = [col.strip() for col in op['groupby'].split(',')]
            data = pd.DataFrame({
                groupby_cols[0]: ['East', 'West', 'North', 'South'],
                op['agg_column']: [254980.50, 193542.25, 186308.75, 152569.50]
            })
            results.append({
                'type': 'groupby',
                'data': data,
                'groupby_columns': groupby_cols,
                'agg_method': op['agg_method'],
                'agg_column': op['agg_column']
            })
    
    return results

def simulate_qa(question, document):
    """Simulate Q&A response"""
    # Mock responses based on question keywords
    question_lower = question.lower()
    
    if 'risk' in question_lower:
        return """Based on the financial reports, the company faces several key risks. Market volatility remains a significant concern, with unpredictable currency fluctuations potentially impacting international operations. Regulatory compliance presents ongoing challenges, particularly with the new environmental standards set to take effect next quarter. Supply chain disruptions continue from last year, with semiconductor shortages affecting production timelines. Cybersecurity threats have increased by 27% year-over-year, requiring additional investment in defensive measures. Finally, the company notes talent retention as a strategic risk, with technical roles experiencing 15% higher turnover than industry averages."""
    
    elif 'revenue' in question_lower or 'profit' in question_lower:
        return """The company's Q4 revenue increased by 12% year-over-year to $128.5 million, exceeding analyst projections by 3.2%. Gross margin improved to 58.3% from 55.7% in the previous year, driven by operational efficiencies and favorable product mix. Operating expenses rose 7% to $48.2 million, primarily due to R&D investments in AI capabilities. Net income reached $18.7 million, representing a 15% increase from the same quarter last year."""
    
    elif 'future' in question_lower or 'outlook' in question_lower:
        return """Management forecasts 8-10% revenue growth for the upcoming fiscal year, supported by strong product pipeline and expanding market opportunities. The company plans to increase R&D investment by 15% to accelerate AI and machine learning capabilities. International expansion into emerging markets is expected to contribute 20% of new revenue growth. Supply chain optimization initiatives are projected to improve gross margins by 1-2 percentage points."""
    
    else:
        return """Based on the available documents, I can provide insights on various aspects of the business. The company has shown strong financial performance with consistent revenue growth and margin expansion. Key focus areas include technological innovation, market expansion, and operational efficiency improvements. For more specific information, please ask about particular topics like financial performance, risk factors, strategic initiatives, or operational metrics."""

def simulate_summary(document_name, style):
    """Simulate document summary generation"""
    if style == "Bullet Points":
        return f"""**Summary of {document_name}**

• Q4 revenue increased by 12% year-over-year to $128.5 million, exceeding analyst projections by 3.2%
• Gross margin improved to 58.3% from 55.7% in the previous year, driven by operational efficiencies and favorable product mix
• Operating expenses rose 7% to $48.2 million, primarily due to R&D investments in AI capabilities
• Net income reached $18.7 million, representing a 15% increase from the same quarter last year
• Cash and short-term investments totaled $342 million at quarter's end
• Board approved a new $50 million share repurchase program effective next quarter
• Company faces risk factors including supply chain disruptions, cybersecurity threats, and regulatory changes
• Management forecasts 8-10% revenue growth for the upcoming fiscal year"""
    else:
        return f"""**Summary of {document_name}**

The Q4 financial report demonstrates strong performance across key metrics, with revenue reaching $128.5 million, a 12% increase year-over-year that exceeded analyst expectations. This growth was complemented by significant margin improvements, as gross margin expanded to 58.3% from 55.7% in the previous year, reflecting successful implementation of operational efficiencies and a strategic shift toward higher-margin product offerings.

While operating expenses increased by 7% to $48.2 million, this rise was strategic and largely attributable to expanded investments in research and development, particularly in artificial intelligence capabilities that position the company for future growth opportunities. These investments did not impede profitability, as net income grew by 15% to $18.7 million compared to the same quarter last year.

The company maintains a strong financial position with $342 million in cash and short-term investments, providing substantial flexibility for both organic and inorganic growth initiatives. This financial strength enabled the board to approve a new $50 million share repurchase program scheduled to commence next quarter, signaling confidence in the company's future prospects.

Looking ahead, management has issued guidance for 8-10% revenue growth in the upcoming fiscal year, while acknowledging several risk factors that may impact performance, including ongoing supply chain challenges, increasing cybersecurity threats, and evolving regulatory requirements across key markets."""

def generate_markdown_report(title, sections):
    """Generate markdown report from title and sections"""
    markdown = f"# {title}\n\n"
    
    for section in sections:
        markdown += f"## {section['heading']}\n\n{section['content']}\n\n"
    
    # Add timestamp
    now = datetime.now()
    markdown += f"---\n\nGenerated on {now.strftime('%Y-%m-%d %H:%M:%S')}"
    
    return markdown

# Page configuration
st.set_page_config(
    page_title="Intelligent Report Generator",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .sidebar-header {
        font-size: 1.2rem;
        font-weight: bold;
        color: #1f77b4;
        margin-bottom: 1rem;
    }
    .metric-card {
        background-color: #f8f9fa;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #1f77b4;
    }
    .stButton > button {
        width: 100%;
        margin-top: 0.5rem;
    }
    .file-info {
        background-color: #e8f4fd;
        padding: 0.5rem;
        border-radius: 0.25rem;
        margin: 0.5rem 0;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'uploaded_files' not in st.session_state:
    st.session_state.uploaded_files = []
if 'csv_data' not in st.session_state:
    st.session_state.csv_data = ""
if 'analysis_results' not in st.session_state:
    st.session_state.analysis_results = None
if 'qa_history' not in st.session_state:
    st.session_state.qa_history = []
if 'summaries' not in st.session_state:
    st.session_state.summaries = {}
if 'reports' not in st.session_state:
    st.session_state.reports = []

# Sidebar
with st.sidebar:
    st.markdown('<div class="sidebar-header">🤖 Intelligent Report Generator</div>', unsafe_allow_html=True)
    
    # API Configuration
    st.subheader("🔧 API Configuration")
    analytics_api = st.text_input(
        "Analytics API URL",
        value="http://analytics_api:8001",
        help="URL for the analytics API endpoint"
    )
    rag_backend = st.text_input(
        "RAG Backend URL",
        value="http://rag_backend:8000",
        help="URL for the RAG backend endpoint"
    )
    
    # File Upload
    st.subheader("📁 File Upload")
    uploaded_file = st.file_uploader(
        "Upload Text Files",
        type=['txt'],
        help="Upload .txt files up to 50MB"
    )
    
    if uploaded_file is not None:
        # Check file size (50MB limit)
        if uploaded_file.size > 50 * 1024 * 1024:
            st.error("File is too large. Maximum file size is 50MB.")
        else:
            # Add file to session state if not already present
            file_info = {
                'name': uploaded_file.name,
                'size': uploaded_file.size,
                'date': datetime.now().isoformat(),
                'content': uploaded_file.read().decode('utf-8')
            }
            
            if not any(f['name'] == file_info['name'] for f in st.session_state.uploaded_files):
                st.session_state.uploaded_files.append(file_info)
                st.success(f"File '{uploaded_file.name}' uploaded successfully!")
            else:
                st.warning(f"File '{uploaded_file.name}' already exists.")
    
    # Display uploaded files
    if st.session_state.uploaded_files:
        st.subheader("📋 Uploaded Files")
        for file in st.session_state.uploaded_files:
            with st.expander(f"📄 {file['name']}"):
                st.write(f"**Size:** {file['size'] / 1024:.1f} KB")
                st.write(f"**Uploaded:** {datetime.fromisoformat(file['date']).strftime('%Y-%m-%d %H:%M')}")
                if st.button(f"Remove {file['name']}", key=f"remove_{file['name']}"):
                    st.session_state.uploaded_files = [f for f in st.session_state.uploaded_files if f['name'] != file['name']]
                    st.rerun()
    
    # CSV Data Input
    st.subheader("📊 CSV Data")
    csv_input = st.text_area(
        "Paste CSV Data",
        value=st.session_state.csv_data,
        height=150,
        help="Paste CSV data here for analysis"
    )
    if csv_input != st.session_state.csv_data:
        st.session_state.csv_data = csv_input
    
    

# Main content
st.markdown('<div class="main-header">🤖 Intelligent Report Generator</div>', unsafe_allow_html=True)

# Tabs
tab1, tab2, tab3, tab4 = st.tabs(["📊 Analyze", "❓ Q&A", "📝 Summaries", "📋 Reports"])

# Tab 1: Analyze
with tab1:
    st.header("📊 Data Analysis")
    
    # Data source selection
    col1, col2 = st.columns(2)
    with col1:
        data_source = st.radio(
            "Data Source",
            ["Use pasted CSV", "Use uploaded CSV"],
            help="Choose the source of your CSV data"
        )
    
    with col2:
        if data_source == "Use uploaded CSV" and st.session_state.uploaded_files:
            csv_files = [f for f in st.session_state.uploaded_files if f['name'].endswith('.csv')]
            if csv_files:
                selected_csv = st.selectbox("Select CSV file", [f['name'] for f in csv_files])
            else:
                st.warning("No CSV files uploaded. Please upload a CSV file or use pasted CSV data.")
                data_source = "Use pasted CSV"
        else:
            selected_csv = None
    
    # Operations configuration
    st.subheader("🔧 Analysis Operations")
    
    # Initialize operations in session state
    if 'operations' not in st.session_state:
        st.session_state.operations = [{'type': 'describe', 'column': '', 'groupby': '', 'agg_method': 'mean', 'agg_column': ''}]
    
    # Display operations
    for i, op in enumerate(st.session_state.operations):
        col1, col2, col3, col4, col5 = st.columns([2, 2, 2, 2, 1])
        
        with col1:
            op['type'] = st.selectbox(
                "Operation Type",
                ['describe', 'sum', 'groupby'],
                key=f"op_type_{i}"
            )
        
        with col2:
            if op['type'] == 'sum':
                op['column'] = st.text_input("Column", key=f"op_col_{i}")
            elif op['type'] == 'groupby':
                op['groupby'] = st.text_input("Group By Columns (comma-separated)", key=f"op_groupby_{i}")
        
        with col3:
            if op['type'] == 'groupby':
                op['agg_method'] = st.selectbox(
                    "Aggregation Method",
                    ['mean', 'sum', 'count', 'min', 'max'],
                    key=f"op_agg_method_{i}"
                )
        
        with col4:
            if op['type'] == 'groupby':
                op['agg_column'] = st.text_input("Aggregate Column", key=f"op_agg_col_{i}")
        
        with col5:
            if st.button("🗑️", key=f"delete_op_{i}"):
                if len(st.session_state.operations) > 1:
                    st.session_state.operations.pop(i)
                    st.rerun()
                else:
                    st.warning("You must have at least one operation.")
    
    # Add operation button
    if st.button("➕ Add Operation"):
        st.session_state.operations.append({'type': 'describe', 'column': '', 'groupby': '', 'agg_method': 'mean', 'agg_column': ''})
        st.rerun()
    
    # Run analysis button
    if st.button("🚀 Run Analysis", type="primary"):
        if data_source == "Use pasted CSV" and not st.session_state.csv_data.strip():
            st.error("Please paste some CSV data.")
        elif data_source == "Use uploaded CSV" and not selected_csv:
            st.error("Please select a CSV file.")
        else:
            with st.spinner("Running analysis..."):
                # Simulate analysis (in real app, this would call the analytics API)
                st.session_state.analysis_results = simulate_analysis(st.session_state.operations)
                st.success("Analysis completed!")
    
    # Display results
    if st.session_state.analysis_results:
        st.subheader("📈 Analysis Results")
        
        for i, result in enumerate(st.session_state.analysis_results):
            with st.expander(f"Result {i+1}: {result['type']}", expanded=True):
                if result['type'] == 'describe':
                    st.dataframe(result['data'], use_container_width=True)
                elif result['type'] == 'sum':
                    col1, col2 = st.columns([1, 2])
                    with col1:
                        st.metric(f"Sum of {result['column']}", f"{result['value']:,.2f}")
                    with col2:
                        # Create a simple bar chart
                        fig = go.Figure(data=[go.Bar(x=[result['column']], y=[result['value']])])
                        fig.update_layout(title=f"Sum of {result['column']}", height=300)
                        st.plotly_chart(fig, use_container_width=True)
                elif result['type'] == 'groupby':
                    st.dataframe(result['data'], use_container_width=True)
                    
                    # Create visualization
                    if len(result['data']) > 0:
                        fig = px.bar(
                            result['data'],
                            x=result['groupby_columns'][0] if result['groupby_columns'] else 'Group',
                            y=result['agg_column'],
                            title=f"{result['agg_method'].title()} of {result['agg_column']} by {', '.join(result['groupby_columns'])}"
                        )
                        st.plotly_chart(fig, use_container_width=True)

# Tab 2: Q&A
with tab2:
    st.header("❓ Question & Answer")
    
    # Document selection
    if st.session_state.uploaded_files:
        doc_options = ["All Documents"] + [f['name'] for f in st.session_state.uploaded_files]
        selected_doc = st.selectbox("Select Document", doc_options)
    else:
        selected_doc = "All Documents"
        st.info("Upload some documents to enable Q&A functionality.")
    
    # Question input
    question = st.text_input("Your Question", placeholder="Ask a question about your documents...")
    
    col1, col2 = st.columns([3, 1])
    with col1:
        if st.button("📤 Ask Question", type="primary", disabled=not question.strip()):
            with st.spinner("Processing your question..."):
                # Simulate Q&A (in real app, this would call the RAG backend)
                answer = simulate_qa(question, selected_doc)
                
                # Add to history
                qa_item = {
                    'question': question,
                    'answer': answer,
                    'document': selected_doc,
                    'timestamp': datetime.now().isoformat()
                }
                st.session_state.qa_history.insert(0, qa_item)
                st.success("Question answered!")
    
    with col2:
        if st.session_state.qa_history:
            if st.button("🗑️ Clear History"):
                st.session_state.qa_history = []
                st.rerun()
    
    # Display Q&A history
    if st.session_state.qa_history:
        st.subheader("📚 Q&A History")
        for i, qa in enumerate(st.session_state.qa_history):
            with st.expander(f"Q: {qa['question'][:50]}...", expanded=i==0):
                st.write(f"**Question:** {qa['question']}")
                st.write(f"**Document:** {qa['document']}")
                st.write(f"**Answer:** {qa['answer']}")
                st.write(f"**Timestamp:** {datetime.fromisoformat(qa['timestamp']).strftime('%Y-%m-%d %H:%M:%S')}")
    else:
        st.info("Ask a question to see the Q&A history here.")

# Tab 3: Summaries
with tab3:
    st.header("📝 Document Summaries")
    
    # Document selection
    if st.session_state.uploaded_files:
        doc_options = [f['name'] for f in st.session_state.uploaded_files]
        summary_doc = st.selectbox("Select Document for Summary", doc_options)
        
        # Summary style
        summary_style = st.radio("Summary Style", ["Bullet Points", "Narrative"])
        
        if st.button("📋 Generate Summary", type="primary"):
            with st.spinner("Generating summary..."):
                # Simulate summary generation (in real app, this would call the RAG backend)
                summary = simulate_summary(summary_doc, summary_style)
                
                # Store summary
                st.session_state.summaries[summary_doc] = {
                    'content': summary,
                    'style': summary_style,
                    'timestamp': datetime.now().isoformat()
                }
                st.success("Summary generated!")
        
        # Display existing summaries
        if st.session_state.summaries:
            st.subheader("📚 Generated Summaries")
            for doc_name, summary_info in st.session_state.summaries.items():
                with st.expander(f"📄 {doc_name} - {summary_info['style']}", expanded=True):
                    st.write(summary_info['content'])
                    st.caption(f"Generated on {datetime.fromisoformat(summary_info['timestamp']).strftime('%Y-%m-%d %H:%M:%S')}")
                    
                    if st.button(f"🗑️ Delete Summary", key=f"delete_summary_{doc_name}"):
                        del st.session_state.summaries[doc_name]
                        st.rerun()
    else:
        st.info("Upload some documents to enable summary generation.")

# Tab 4: Reports
with tab4:
    st.header("📋 Custom Reports")
    
    # Report creation
    col1, col2 = st.columns([2, 1])
    
    with col1:
        report_title = st.text_input("Report Title", placeholder="Enter report title...")
        
        # Report sections
        if 'report_sections' not in st.session_state:
            st.session_state.report_sections = [{'heading': '', 'content': ''}]
        
        st.subheader("📑 Report Sections")
        for i, section in enumerate(st.session_state.report_sections):
            with st.expander(f"Section {i+1}", expanded=True):
                section['heading'] = st.text_input("Section Heading", key=f"section_heading_{i}")
                section['content'] = st.text_area("Section Content", key=f"section_content_{i}", height=100)
                
                if st.button("🗑️ Remove Section", key=f"remove_section_{i}"):
                    if len(st.session_state.report_sections) > 1:
                        st.session_state.report_sections.pop(i)
                        st.rerun()
                    else:
                        st.warning("You must have at least one section.")
        
        if st.button("➕ Add Section"):
            st.session_state.report_sections.append({'heading': '', 'content': ''})
            st.rerun()
    
    with col2:
        if st.button("📄 Generate Report", type="primary", disabled=not report_title.strip()):
            # Validate sections
            valid_sections = [s for s in st.session_state.report_sections if s['heading'].strip() and s['content'].strip()]
            
            if not valid_sections:
                st.error("Please add at least one section with heading and content.")
            else:
                with st.spinner("Generating report..."):
                    # Generate markdown report
                    markdown_report = generate_markdown_report(report_title, valid_sections)
                    
                    # Store report
                    report_info = {
                        'title': report_title,
                        'content': markdown_report,
                        'sections': valid_sections,
                        'timestamp': datetime.now().isoformat()
                    }
                    st.session_state.reports.append(report_info)
                    st.success("Report generated!")
    
    # Display generated reports
    if st.session_state.reports:
        st.subheader("📚 Generated Reports")
        for i, report in enumerate(st.session_state.reports):
            with st.expander(f"📄 {report['title']}", expanded=True):
                st.markdown(report['content'])
                st.caption(f"Generated on {datetime.fromisoformat(report['timestamp']).strftime('%Y-%m-%d %H:%M:%S')}")
                
                col1, col2 = st.columns([1, 1])
                with col1:
                    # Download button
                    st.download_button(
                        label="📥 Download .md",
                        data=report['content'],
                        file_name=f"{report['title'].replace(' ', '_').lower()}_report.md",
                        mime="text/markdown"
                    )
                
                with col2:
                    if st.button(f"🗑️ Delete Report", key=f"delete_report_{i}"):
                        st.session_state.reports.pop(i)
                        st.rerun()

# Run the Streamlit app
if __name__ == "__main__":
    # This will be handled by Streamlit when running with: streamlit run app.py
    pass
