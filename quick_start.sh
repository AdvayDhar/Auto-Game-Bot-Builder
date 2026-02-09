#!/bin/bash

# AI Game Bot Builder - Quick Start Script

echo "🎮 AI Game Bot Builder - Quick Start"
echo "===================================="
echo ""

# Check Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 not found. Please install Python 3.8 or higher."
    exit 1
fi

echo "✓ Python 3 found: $(python3 --version)"

# Install dependencies
echo ""
echo "📦 Installing dependencies..."
pip install -q -r requirements.txt

if [ $? -eq 0 ]; then
    echo "✓ Dependencies installed successfully"
else
    echo "❌ Failed to install dependencies"
    exit 1
fi

# Instructions
echo ""
echo "🚀 Setup Complete!"
echo ""
echo "Next steps:"
echo "1. Get a Gemini API key from: https://makersuite.google.com/app/apikey"
echo "2. Open your game in a window (not fullscreen)"
echo "3. Run: python3 main.py"
echo ""
echo "The interface will guide you through:"
echo "  • Selecting the game window"
echo "  • Entering game name and API key"
echo "  • Starting the bot"
echo ""
echo "Ready to start? Run: python3 main.py"
