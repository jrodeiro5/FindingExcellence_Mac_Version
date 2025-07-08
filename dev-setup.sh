#!/bin/bash

# FindingExcellence Mac Version - Quick Development Setup
# This script sets up the development environment quickly

echo "🔍 FindingExcellence Mac Version - Development Setup"
echo "=================================================="

# Check if we're on macOS
if [[ "$OSTYPE" != "darwin"* ]]; then
    echo "⚠️  Warning: This is the Mac version, but you're not on macOS"
    echo "   You may want to use the Windows version instead."
fi

# Check Python version
python_version=$(python3 --version 2>&1)
if [[ $? -eq 0 ]]; then
    echo "✅ Found: $python_version"
else
    echo "❌ Python 3 not found. Please install Python 3.8+"
    exit 1
fi

# Check if virtual environment exists
if [[ ! -d "venv" ]]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
    echo "✅ Virtual environment created"
fi

# Activate virtual environment
echo "🔄 Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "📥 Installing dependencies..."
pip install --upgrade pip
pip install -r build_resources/requirements.txt

if [[ $? -eq 0 ]]; then
    echo "✅ Dependencies installed successfully"
else
    echo "❌ Failed to install dependencies"
    exit 1
fi

# Set permissions
echo "🔧 Setting permissions..."
chmod +x install_executable.sh
chmod +x build_resources/build.sh

# Create directories
echo "📁 Creating directories..."
mkdir -p build_resources/output
mkdir -p build_resources/build
mkdir -p dist
mkdir -p logs

echo ""
echo "🎉 Development setup complete!"
echo ""
echo "📋 Available commands:"
echo "   python3 main.py          - Run the application"
echo "   make run                 - Run the application (with Makefile)"
echo "   make build               - Build the Mac app bundle"
echo "   make help                - Show all available commands"
echo "   ./install_executable.sh  - Full installation and build"
echo ""
echo "🚀 To start developing:"
echo "   source venv/bin/activate  # Activate virtual environment"
echo "   python3 main.py          # Run the application"
echo ""
