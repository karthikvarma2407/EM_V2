#!/bin/bash

echo "🚀 Starting MDM Level Prediction System..."

# Check if virtual environment is activated
if [[ "$VIRTUAL_ENV" == "" ]]; then
    echo "📦 Activating virtual environment..."
    source venv/bin/activate
fi

# Check if .env file exists
if [ ! -f .env ]; then
    echo "⚠️  .env file not found. Please copy env.example to .env and configure your settings."
    echo "   cp env.example .env"
    exit 1
fi

# Install Python dependencies if needed
echo "📚 Checking Python dependencies..."
pip install -r requirements.txt

# Start the FastAPI backend
echo "🔧 Starting FastAPI backend..."
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000 &

# Wait a moment for backend to start
sleep 3

# Check if backend is running
if curl -s http://localhost:8000/health > /dev/null; then
    echo "✅ Backend is running at http://localhost:8000"
    echo "📖 API documentation available at http://localhost:8000/docs"
else
    echo "❌ Backend failed to start"
    exit 1
fi

echo ""
echo "🎉 MDM Level Prediction System is now running!"
echo ""
echo "📱 Frontend: http://localhost:3000 (run 'cd frontend && npm start' in another terminal)"
echo "🔧 Backend API: http://localhost:8000"
echo "📖 API Docs: http://localhost:8000/docs"
echo "💚 Health Check: http://localhost:8000/health"
echo ""
echo "Press Ctrl+C to stop the backend server"
echo ""

# Wait for user to stop
wait
