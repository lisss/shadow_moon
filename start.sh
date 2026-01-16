#!/bin/bash

echo "🌙 Starting Shadow Moon - Moon Phase Tracker"
echo "======================================="
echo ""

if [ ! -d "venv" ]; then
    echo "❌ Virtual environment not found!"
    echo "Run: python3 -m venv venv"
    exit 1
fi

if [ ! -d "venv/lib/python*/site-packages/flask" ]; then
    echo "📦 Installing backend dependencies..."
    source venv/bin/activate
    pip install -r backend/requirements.txt
    deactivate
fi

if [ ! -d "frontend/node_modules" ]; then
    echo "📦 Installing frontend dependencies..."
    cd frontend
    npm install
    cd ..
fi

echo "Starting services..."
echo ""

echo "🐍 Starting Flask API on http://localhost:5555"
cd backend
source ../venv/bin/activate
python app.py > ../backend.log 2>&1 &
BACKEND_PID=$!
cd ..

sleep 2

echo "⚛️  Starting React app on http://localhost:3000"
cd frontend
npm start > ../frontend.log 2>&1 &
FRONTEND_PID=$!
cd ..

echo ""
echo "✅ Shadow Moon is running!"
echo ""
echo "🌐 Frontend: http://localhost:3000"
echo "🔌 Backend API: http://localhost:5555"
echo ""
echo "📋 Backend PID: $BACKEND_PID"
echo "📋 Frontend PID: $FRONTEND_PID"
echo ""
echo "📄 Logs:"
echo "   Backend: tail -f backend.log"
echo "   Frontend: tail -f frontend.log"
echo ""
echo "🛑 To stop:"
echo "   kill $BACKEND_PID $FRONTEND_PID"
echo "   Or use: pkill -f \"python app.py\" && pkill -f \"react-scripts\""
echo ""

echo $BACKEND_PID > .backend.pid
echo $FRONTEND_PID > .frontend.pid

echo "💡 Press Ctrl+C to view this info again, or just close this terminal"
echo "   (services will continue running in background)"
