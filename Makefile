.PHONY: help run stop send-email docker-up docker-down install clean

help:
	@echo "🌙 Shadow Moon - Available Commands"
	@echo "===================================="
	@echo ""
	@echo "Running the App:"
	@echo "  make run            - Start the app (backend + frontend)"
	@echo "  make stop           - Stop all services"
	@echo "  make docker-up      - Start with Docker"
	@echo "  make docker-down    - Stop Docker containers"
	@echo ""
	@echo "Sending Messages:"
	@echo "  make send-email     - Send moon phase email"
	@echo ""
	@echo "Setup:"
	@echo "  make install        - Install all dependencies"
	@echo "  make clean          - Clean up temp files"
	@echo ""

run:
	@echo "🌙 Starting Shadow Moon..."
	./start.sh

stop:
	@echo "🛑 Stopping Shadow Moon..."
	./stop.sh

docker-up:
	@echo "🐳 Starting Shadow Moon with Docker..."
	./run-docker

docker-down:
	@echo "🐳 Stopping Docker containers..."
	docker-compose down

send-email:
	@echo "📧 Sending email..."
	@cd backend && source ../venv/bin/activate && python send_moon.py

install:
	@echo "📦 Installing dependencies..."
	@echo "Installing backend dependencies..."
	@cd backend && source ../venv/bin/activate && pip install -r requirements.txt
	@echo "Installing frontend dependencies..."
	@cd frontend && npm install
	@echo "✅ All dependencies installed!"

setup-venv:
	@echo "🔧 Setting up Python virtual environment..."
	python3 -m venv venv --clear
	@cd backend && source ../venv/bin/activate && pip install -r requirements.txt
	@echo "✅ Virtual environment ready!"

clean:
	@echo "🧹 Cleaning up..."
	@find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	@find . -type f -name "*.pyc" -delete 2>/dev/null || true
	@find . -type f -name "*.pyo" -delete 2>/dev/null || true
	@find . -type f -name "*.log" -delete 2>/dev/null || true
	@find . -type f -name ".DS_Store" -delete 2>/dev/null || true
	@rm -f backend.log frontend.log 2>/dev/null || true
	@echo "✅ Cleanup complete!"

quickstart: setup-venv install run
	@echo "🚀 Shadow Moon is running!"

dev-backend:
	@echo "🐍 Starting backend only..."
	@cd backend && source ../venv/bin/activate && python app.py

dev-frontend:
	@echo "⚛️  Starting frontend only..."
	@cd frontend && npm start

api-test:
	@echo "🧪 Testing API endpoints..."
	@echo "\n📡 GET /api/moon:"
	@curl -s http://localhost:5555/api/moon | python -m json.tool
	@echo "\n\n🖼️  GET /api/moon/image:"
	@curl -s http://localhost:5555/api/moon/image -o /tmp/test_moon.png && echo "✅ Image saved to /tmp/test_moon.png"

check-backend:
	@curl -s http://localhost:5555/ > /dev/null && echo "✅ Backend is running" || echo "❌ Backend is not running"

check-frontend:
	@curl -s http://localhost:3000/ > /dev/null && echo "✅ Frontend is running" || echo "❌ Frontend is not running"

status: check-backend check-frontend
	@echo "Status check complete!"
