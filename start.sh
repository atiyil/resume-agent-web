#!/bin/bash

echo "=================================="
echo "🤖 AI Resume Screening Agent"
echo "=================================="
echo ""

# Check if .env exists
if [ ! -f .env ]; then
    echo "⚠️  No .env file found!"
    echo "Creating .env from .env.example..."
    cp .env.example .env
    echo ""
    echo "📝 Please edit .env and add your PERPLEXITY_API_KEY"
    echo "Then run this script again."
    exit 1
fi

# Check if API key is set
if grep -q "your_api_key_here" .env; then
    echo "⚠️  Please set your PERPLEXITY_API_KEY in .env file"
    echo "Get your API key from: https://www.perplexity.ai"
    exit 1
fi

echo "✅ Configuration found"
echo "🚀 Starting agent..."
echo ""

python3 main.py
