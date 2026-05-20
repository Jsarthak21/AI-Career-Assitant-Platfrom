#!/bin/bash

# Enhanced Resume Analyzer Startup Script

echo "========================================="
echo "AI Resume Analyzer - Enhanced Version"
echo "========================================="
echo ""

# Install dependencies if not already installed
echo "Installing dependencies..."
pip install -q -r requirements.txt

# Create uploads directory if it doesn't exist
mkdir -p uploads

# Set environment variables
export FLASK_APP=main.py
export FLASK_DEBUG=True
export SECRET_KEY=$(python3 -c 'import os; print(os.urandom(24).hex())')

echo ""
echo "========================================="
echo "Starting Flask Application..."
echo "Server will be available at:"
echo "http://0.0.0.0:5090"
echo "========================================="
echo ""

# Run the application
python main.py
