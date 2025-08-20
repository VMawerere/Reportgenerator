# Intelligent Report Generator - Streamlit Version

A modern, interactive web application built with Streamlit that provides intelligent data analysis, document Q&A, summarization, and custom report generation capabilities.

## Features

### 📊 Data Analysis
- **CSV Data Input**: Paste CSV data directly or upload CSV files
- **Multiple Operations**: Support for describe, sum, and groupby operations
- **Interactive Visualizations**: Charts and graphs using Plotly
- **Real-time Results**: Dynamic analysis with immediate feedback

### ❓ Question & Answer
- **Document Selection**: Choose specific documents or analyze all documents
- **Intelligent Responses**: AI-powered answers based on document content
- **Conversation History**: Track all Q&A interactions
- **Source Attribution**: See which documents informed the answers

### 📝 Document Summaries
- **Multiple Styles**: Choose between bullet points or narrative summaries
- **Document Management**: Upload and manage text documents
- **Summary Storage**: Save and review generated summaries
- **Flexible Formatting**: Customizable summary generation

### 📋 Custom Reports
- **Report Builder**: Create custom reports with multiple sections
- **Markdown Export**: Download reports in Markdown format
- **Section Management**: Add, edit, and remove report sections
- **Report Library**: Store and manage generated reports

## Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd algorithm
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**:
   ```bash
   streamlit run app.py
   ```

4. **Open your browser** and navigate to the URL shown in the terminal (typically `http://localhost:8501`)

## Usage

### Getting Started
1. **Configure APIs**: Set your Analytics API and RAG Backend URLs in the sidebar
2. **Upload Documents**: Upload text files (.txt) for analysis and Q&A
3. **Input Data**: Paste CSV data or upload CSV files for analysis
4. **Start Analyzing**: Use the various tabs to explore different features

### Data Analysis
1. Select your data source (pasted CSV or uploaded file)
2. Configure analysis operations (describe, sum, groupby)
3. Click "Run Analysis" to process your data
4. View results in tables and interactive charts

### Q&A System
1. Select a document or choose "All Documents"
2. Type your question in natural language
3. Receive AI-generated answers based on document content
4. Review conversation history and sources

### Document Summaries
1. Select a document from your uploaded files
2. Choose summary style (bullet points or narrative)
3. Generate comprehensive summaries
4. Save and manage multiple summaries

### Report Generation
1. Enter a report title
2. Add sections with headings and content
3. Generate the final report
4. Download in Markdown format

## Configuration

### API Endpoints
- **Analytics API**: URL for data analysis services
- **RAG Backend**: URL for document retrieval and Q&A services

### File Upload
- **Supported Formats**: .txt files for documents, CSV data for analysis
- **Size Limits**: Maximum 50MB per file
- **Content Types**: Text documents and structured data

## Technical Details

### Built With
- **Streamlit**: Modern web application framework
- **Pandas**: Data manipulation and analysis
- **Plotly**: Interactive data visualizations
- **Python**: Backend logic and processing

### Architecture
- **Frontend**: Streamlit web interface
- **Backend**: Python data processing
- **Data Storage**: Session state management
- **File Handling**: Local file processing and storage

### Dependencies
- `streamlit>=1.28.0`: Web application framework
- `pandas>=2.0.0`: Data analysis library
- `plotly>=5.15.0`: Interactive visualizations
- `requests>=2.31.0`: HTTP library for API calls
- `openpyxl>=3.1.0`: Excel file support
- `xlrd>=2.0.0`: Legacy Excel file support

## Development

### Project Structure
```
algorithm/
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
├── README.md          # This file
└── Index.html         # Original HTML version (for reference)
```

### Running in Development Mode
```bash
streamlit run app.py --server.port 8501 --server.address localhost
```

### Customization
- Modify the `simulate_*` functions to integrate with real APIs
- Add new analysis operations in the operations configuration
- Extend the Q&A system with additional document types
- Customize the UI styling using Streamlit's theming options

## Troubleshooting

### Common Issues
1. **Port Already in Use**: Change the port with `--server.port <port>`
2. **Missing Dependencies**: Ensure all requirements are installed
3. **File Upload Errors**: Check file size and format restrictions
4. **API Connection Issues**: Verify API endpoint URLs and connectivity

### Performance Tips
- Use smaller CSV files for faster analysis
- Limit the number of analysis operations
- Clear session state periodically for large datasets
- Optimize document content for better Q&A performance

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

© 2025 Magic Loops - Intelligent Report Generator v1.0

## Support

For issues and questions:
1. Check the troubleshooting section
2. Review the documentation
3. Open an issue on the repository
4. Contact the development team

---

**Note**: This is a Streamlit conversion of the original HTML-based Intelligent Report Generator. The application maintains all core functionality while providing a modern, interactive web interface.
