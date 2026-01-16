#!/bin/bash

# Stop script for Shadow Moon services

echo "🛑 Stopping Shadow Moon services..."

# Try to stop using PID files
if [ -f ".backend.pid" ]; then
    BACKEND_PID=$(cat .backend.pid)
    if kill -0 $BACKEND_PID 2>/dev/null; then
        kill $BACKEND_PID
        echo "✅ Backend stopped (PID: $BACKEND_PID)"
    fi
    rm .backend.pid
fi

if [ -f ".frontend.pid" ]; then
    FRONTEND_PID=$(cat .frontend.pid)
    if kill -0 $FRONTEND_PID 2>/dev/null; then
        kill $FRONTEND_PID
        echo "✅ Frontend stopped (PID: $FRONTEND_PID)"
    fi
    rm .frontend.pid
fi

# Fallback: kill by process name
pkill -f "python.*app.py" 2>/dev/null && echo "✅ Backend processes stopped"
pkill -f "react-scripts" 2>/dev/null && echo "✅ Frontend processes stopped"
pkill -f "node.*react-scripts" 2>/dev/null

echo ""
echo "🌙 Shadow Moon stopped"
