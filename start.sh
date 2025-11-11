#!/bin/bash

# University Management Platform - Quick Start Script
# This script will start the entire platform with one command

echo "🎓 =================================================="
echo "   University Management Platform - Quick Start"
echo "==================================================="
echo ""

# Check if Docker is installed
if ! command -v docker &> /dev/null; then
    echo "❌ Docker is not installed!"
    echo "   Please install Docker first: https://docs.docker.com/get-docker/"
    exit 1
fi

# Check if Docker Compose is installed
if ! command -v docker-compose &> /dev/null; then
    echo "❌ Docker Compose is not installed!"
    echo "   Please install Docker Compose first"
    exit 1
fi

echo "✅ Docker and Docker Compose are installed"
echo ""

# Stop any existing containers
echo "🛑 Stopping any existing containers..."
docker-compose down 2>/dev/null

echo ""
echo "🚀 Starting services..."
echo "   - PostgreSQL Database"
echo "   - FastAPI Backend"
echo "   - SvelteKit Frontend"
echo ""

# Start services
docker-compose up -d

echo ""
echo "⏳ Waiting for services to start (30 seconds)..."
sleep 10
echo "   ⏳ 10 seconds..."
sleep 10
echo "   ⏳ 20 seconds..."
sleep 10
echo "   ✅ 30 seconds - Services should be ready!"

echo ""
echo "👤 Creating admin user..."
docker-compose exec backend python create_admin.py

echo ""
echo "✅ =================================================="
echo "   Platform is READY!"
echo "==================================================="
echo ""
echo "🌐 Access Points:"
echo "   Frontend:  http://localhost:5173"
echo "   Backend:   http://localhost:8000"
echo "   API Docs:  http://localhost:8000/docs"
echo ""
echo "🔐 Default Login:"
echo "   Username: admin"
echo "   Password: Admin123!"
echo ""
echo "📚 Documentation:"
echo "   - Setup Guide:  SETUP-GUIDE.md"
echo "   - API Docs:     API.md"
echo "   - Completion:   COMPLETION-SUMMARY.md"
echo ""
echo "🛠️  Useful Commands:"
echo "   View logs:      docker-compose logs -f"
echo "   Stop services:  docker-compose down"
echo "   Restart:        docker-compose restart"
echo ""
echo "🎉 Happy University Managing! 🎓"
echo ""
