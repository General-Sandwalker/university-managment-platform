#!/bin/bash

# University Management Platform - Backend Setup Script

echo "========================================="
echo "University Management Platform - Backend"
echo "========================================="
echo ""

# Check if we're in the backend directory
if [ ! -f "requirements.txt" ]; then
    echo "Error: Please run this script from the backend directory"
    exit 1
fi

echo "Step 1: Creating Python virtual environment..."
python3 -m venv venv

echo ""
echo "Step 2: Activating virtual environment..."
source venv/bin/activate

echo ""
echo "Step 3: Upgrading pip..."
pip install --upgrade pip

echo ""
echo "Step 4: Installing dependencies..."
pip install -r requirements.txt

echo ""
echo "Step 5: Setting up environment variables..."
if [ ! -f ".env" ]; then
    cp .env.example .env
    echo "Created .env file from .env.example"
    echo "⚠️  Please edit .env file and update the SECRET_KEY before running in production!"
else
    echo ".env file already exists, skipping..."
fi

echo ""
echo "Step 6: Starting Docker containers..."
cd ..
docker-compose up -d db
echo "Waiting for database to be ready..."
sleep 10

cd backend

echo ""
echo "Step 7: Running database migrations..."
alembic upgrade head

echo ""
echo "========================================="
echo "✅ Backend setup complete!"
echo "========================================="
echo ""
echo "To start the development server:"
echo "  1. Activate the virtual environment: source venv/bin/activate"
echo "  2. Run: uvicorn app.main:app --reload"
echo ""
echo "Or use Docker:"
echo "  cd .. && docker-compose up"
echo ""
echo "API Documentation will be available at:"
echo "  - Swagger UI: http://localhost:8000/docs"
echo "  - ReDoc: http://localhost:8000/redoc"
echo ""
echo "⚠️  Don't forget to create an admin user!"
echo "========================================="
