#!/bin/bash

# Simple Demo Setup (No TensorFlow Required)

echo "🛡️  Suraksha Drishti - Quick Demo Setup"
echo "========================================="
echo ""
echo "⚠️  Python 3.14 detected - TensorFlow not compatible"
echo "✓  Using DEMO mode (no TensorFlow required)"
echo ""

# Activate venv if it exists, create if not
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
fi

source venv/bin/activate

echo "📥 Installing minimal dependencies..."
pip install --upgrade pip --quiet
pip install flask flask-cors numpy pillow opencv-python-headless --quiet

if [ $? -eq 0 ]; then
    echo "✓ Dependencies installed!"
else
    echo "❌ Installation failed"
    exit 1
fi

# Create directories
mkdir -p models uploads

echo ""
echo "🤖 Testing demo model..."
python model_demo.py

if [ $? -eq 0 ]; then
    echo ""
    echo "✅ Setup complete!"
    echo ""
    echo "🚀 Starting API server..."
    echo ""
    python api_demo.py
else
    echo "❌ Setup failed"
    exit 1
fi
