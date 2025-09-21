#!/bin/bash

# AIMODELWIKI Startup Script
# This script sets up and runs the AIMODELWIKI application

echo "🚀 Starting AIMODELWIKI..."
echo "=========================="

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.8+ and try again."
    exit 1
fi

# Check if pip is installed
if ! command -v pip3 &> /dev/null; then
    echo "❌ pip3 is not installed. Please install pip and try again."
    exit 1
fi

echo "✅ Python and pip are available"

# Install dependencies
echo "📦 Installing dependencies..."
pip3 install -r requirements.txt

if [ $? -ne 0 ]; then
    echo "❌ Failed to install dependencies. Please check your Python environment."
    exit 1
fi

echo "✅ Dependencies installed successfully"

# Seed the database
echo "🌱 Seeding database with sample data..."
python3 seed_data.py

if [ $? -ne 0 ]; then
    echo "⚠️  Database seeding failed, but continuing with startup..."
fi

echo "✅ Database setup complete"

# Start the application
echo "🎉 Starting AIMODELWIKI server..."
echo ""
echo "📍 Application will be available at: http://localhost:8000"
echo "📚 API Documentation: http://localhost:8000/api/docs"
echo "🔍 Interactive Docs: http://localhost:8000/api/redoc"
echo ""
echo "Press Ctrl+C to stop the server"
echo "=========================="

# Start uvicorn server
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
