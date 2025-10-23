#!/bin/bash

# Advanced Graph Visualization - Quick Start Script
# This script checks dependencies and runs the application

echo "🎯 Advanced Graph Visualization System"
echo "======================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.8 or higher."
    exit 1
fi

echo "✓ Python found: $(python3 --version)"

# Check if pip is installed
if ! python3 -m pip --version &> /dev/null; then
    echo "❌ pip is not installed. Please install pip."
    exit 1
fi

echo "✓ pip found"

# Install dependencies
echo ""
echo "📦 Installing dependencies..."
python3 -m pip install -q -r requirements.txt

if [ $? -ne 0 ]; then
    echo "❌ Failed to install dependencies"
    exit 1
fi

echo "✓ Dependencies installed"

# Run feature demo
echo ""
echo "🧪 Running feature tests..."
python3 demo_features.py

if [ $? -ne 0 ]; then
    echo "⚠️  Some tests failed, but continuing..."
fi

# Start the application
echo ""
echo "🚀 Starting the application..."
echo ""
echo "📍 Access the app at: http://localhost:8050"
echo "📍 Press Ctrl+C to stop the server"
echo ""
echo "Starting in 3 seconds..."
sleep 3

python3 app.py
