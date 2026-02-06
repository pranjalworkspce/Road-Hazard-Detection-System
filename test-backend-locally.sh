#!/bin/bash

echo "🚀 Starting CivicGuard Backend with Real YOLO Model"

# Navigate to backend directory
cd backend

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "📥 Installing dependencies..."
pip install -r requirements.txt

# Check if YOLO model exists
if [ ! -f "yolov8n.pt" ]; then
    echo "🤖 Downloading YOLO model..."
    python -c "from ultralytics import YOLO; YOLO('yolov8n.pt')"
fi

# Set environment variables for local testing
export MONGO_URL="mongodb://localhost:27017"
export DB_NAME="civicguard"
export CORS_ORIGINS="http://localhost:3000,https://your-vercel-url.vercel.app"

echo "🎯 Starting FastAPI server with real YOLO detection..."
echo "📍 Backend will be available at: http://localhost:8000"
echo "📖 API docs will be available at: http://localhost:8000/docs"
echo ""
echo "🔗 To connect your frontend:"
echo "   Set REACT_APP_BACKEND_URL=http://localhost:8000"
echo "   Set REACT_APP_DEMO_MODE=false"
echo ""

# Start the server
python -m uvicorn server:app --reload --host 0.0.0.0 --port 8000