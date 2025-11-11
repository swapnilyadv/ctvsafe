#!/bin/bash

# Suraksha Drishti - Quick Setup Script
# This script sets up the AI model and starts the API server

echo "🛡️  Suraksha Drishti - AI Model Setup"
echo "======================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.8+ first."
    exit 1
fi

echo "✓ Python 3 found: $(python3 --version)"
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
    echo "✓ Virtual environment created"
else
    echo "✓ Virtual environment already exists"
fi

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source venv/bin/activate

# Upgrade pip
echo ""
echo "📦 Upgrading pip..."
pip install --upgrade pip --quiet

# Install minimal dependencies first
echo ""
echo "📥 Installing core dependencies..."
pip install flask flask-cors numpy pillow opencv-python-headless requests scikit-learn --quiet

if [ $? -ne 0 ]; then
    echo "❌ Failed to install core dependencies"
    exit 1
fi

echo "✓ Core dependencies installed"

# Detect system and install TensorFlow
echo ""
echo "🔍 Detecting system architecture..."

if [[ $(uname -m) == 'arm64' ]] && [[ $(uname) == 'Darwin' ]]; then
    echo "✓ Detected: Apple Silicon Mac"
    echo "📥 Installing tensorflow-macos (this may take a few minutes)..."
    pip install tensorflow-macos==2.14.0 --quiet
else
    echo "✓ Detected: Intel/AMD system"
    echo "📥 Installing tensorflow (this may take a few minutes)..."
    pip install tensorflow==2.14.0 --quiet
fi

if [ $? -eq 0 ]; then
    echo "✓ TensorFlow installed successfully"
else
    echo "⚠️  TensorFlow installation had issues, but continuing..."
fi

# Create models directory
echo ""
echo "📁 Creating directories..."
mkdir -p models
mkdir -p uploads
echo "✓ Directories created"

# Initialize model
echo ""
echo "🤖 Initializing AI model..."
echo "This will download MobileNetV2 weights (~14MB)..."
echo ""

python model.py

if [ $? -eq 0 ]; then
    echo ""
    echo "✅ Setup complete!"
    echo ""
    echo "======================================"
    echo "🚀 Starting API Server..."
    echo "======================================"
    echo ""
    python api.py
else
    echo ""
    echo "⚠️  Model initialization had issues."
    echo "You can try running manually: python api.py"
    exit 1
fi
