#!/bin/bash

echo "========================================"
echo "Intelligent Report Generator"
echo "Streamlit Application Launcher"
echo "========================================"
echo

echo "Installing dependencies..."
pip install -r requirements.txt

echo
echo "Starting the application..."
echo
echo "The app will open in your default browser."
echo "If it doesn't open automatically, go to: http://localhost:8501"
echo
echo "Press Ctrl+C to stop the application."
echo

streamlit run app.py
