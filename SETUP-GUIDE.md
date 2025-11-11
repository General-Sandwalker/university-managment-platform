# 🚀 University Management Platform - Complete Setup Guide

Complete guide to get the entire platform running with Docker.

## 📋 Prerequisites

- **Docker**: Version 20.10+
- **Docker Compose**: Version 2.0+
- **Git**: For cloning the repository
- **Web Browser**: Chrome, Firefox, or Edge

### Install Docker

#### Linux
```bash
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh
sudo usermod -aG docker $USER
```

#### macOS
Download [Docker Desktop for Mac](https://www.docker.com/products/docker-desktop)

#### Windows
Download [Docker Desktop for Windows](https://www.docker.com/products/docker-desktop)

## 🏃‍♂️ Quick Start (5 Minutes)

### 1. Start All Services

```bash
cd university-managment-platform

# Start database, backend, and frontend
docker-compose up -d

# Wait for services to be ready (about 30 seconds)
docker-compose logs -f backend
# Press Ctrl+C when you see "Application startup complete"
```

### 2. Create Admin User

```bash
docker-compose exec backend python create_admin.py
```

### 3. Access the Platform

Open your browser and navigate to:

- **Frontend**: http://localhost:5173
- **API Documentation**: http://localhost:8000/docs
- **Backend API**: http://localhost:8000

### 4. Login

```
Login: admin
Password: Admin123!
```

**🎉 That's it! You're ready to use the platform!**

---

## 📊 Service Architecture

```
┌─────────────────────────────────────────────────────┐
│                   Docker Network                     │
├─────────────────────────────────────────────────────┤
│                                                       │
│  ┌─────────────┐  ┌──────────────┐  ┌────────────┐ │
│  │  Frontend   │  │   Backend    │  │  Database  │ │
│  │  (Svelte)   │→ │  (FastAPI)   │→ │ (Postgres) │ │
│  │   :5173     │  │    :8000     │  │   :5432    │ │
│  └─────────────┘  └──────────────┘  └────────────┘ │
│                                                       │
└─────────────────────────────────────────────────────┘
```

## 🔍 Detailed Setup

### Check Service Status

```bash
# View all running containers
docker-compose ps

# Expected output:
# NAME                    STATUS              PORTS
# university_db           Up (healthy)        0.0.0.0:5432->5432/tcp
# university_backend      Up                  0.0.0.0:8000->8000/tcp
# university_frontend     Up                  0.0.0.0:5173->5173/tcp
```

### View Logs

```bash
# All services
docker-compose logs -f

# Specific service
docker-compose logs -f backend
docker-compose logs -f frontend
docker-compose logs -f db
```

### Stop Services

```bash
# Stop all services
docker-compose down

# Stop and remove volumes (⚠️ deletes database data)
docker-compose down -v
```

### Restart Services

```bash
# Restart all
docker-compose restart

# Restart specific service
docker-compose restart backend
docker-compose restart frontend
```

## 🛠️ Development Mode

### Backend Development

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run locally
uvicorn app.main:app --reload --port 8000
```

### Frontend Development

```bash
cd frontend

# Install dependencies
npm install

# Run locally
npm run dev
```

### Database Access

```bash
# Connect to PostgreSQL
docker-compose exec db psql -U postgres -d university_db

# Run SQL commands
\dt                    # List tables
\d users              # Describe users table
SELECT * FROM users;  # Query users
\q                    # Quit
```

## 📦 Port Configuration

| Service  | Port | URL                      |
|----------|------|--------------------------|
| Frontend | 5173 | http://localhost:5173    |
| Backend  | 8000 | http://localhost:8000    |
| Database | 5432 | localhost:5432           |
| API Docs | 8000 | http://localhost:8000/docs |

### Change Ports

Edit `docker-compose.yml`:

```yaml
services:
  frontend:
    ports:
      - "3000:5173"  # Change host port to 3000
  
  backend:
    ports:
      - "8080:8000"  # Change host port to 8080
```

Then restart:
```bash
docker-compose down
docker-compose up -d
```

## 🔧 Configuration

### Environment Variables

#### Backend (`backend/.env`)
```env
DATABASE_URL=postgresql://postgres:postgres@db:5432/university_db
SECRET_KEY=your-super-secret-key-change-this-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=1440
```

#### Frontend (`frontend/.env`)
```env
PUBLIC_API_URL=http://localhost:8000
VITE_API_URL=http://localhost:8000
PUBLIC_APP_NAME=University Management Platform
```

## 🗄️ Database Management

### Backup Database

```bash
# Create backup
docker-compose exec db pg_dump -U postgres university_db > backup.sql

# Restore backup
docker-compose exec -T db psql -U postgres university_db < backup.sql
```

### Reset Database

```bash
# Stop services
docker-compose down

# Remove database volume
docker volume rm university-managment-platform_postgres_data

# Restart services (will create fresh database)
docker-compose up -d

# Recreate admin user
docker-compose exec backend python create_admin.py
```

### Run Migrations

```bash
# Apply migrations
docker-compose exec backend alembic upgrade head

# Create new migration
docker-compose exec backend alembic revision --autogenerate -m "description"

# Rollback last migration
docker-compose exec backend alembic downgrade -1
```

## 🧪 Testing

### Backend Tests

```bash
cd backend
pytest
```

### Frontend Tests

```bash
cd frontend
npm run test
```

### API Testing

Use the interactive API documentation:
1. Open http://localhost:8000/docs
2. Click "Authorize" button
3. Login to get token
4. Test endpoints

## 🐛 Troubleshooting

### Issue: Port Already in Use

```bash
# Find process using port 8000
lsof -i :8000  # Linux/Mac
netstat -ano | findstr :8000  # Windows

# Kill the process or change port in docker-compose.yml
```

### Issue: Database Connection Failed

```bash
# Check database is running
docker-compose ps db

# Check database logs
docker-compose logs db

# Restart database
docker-compose restart db
```

### Issue: Backend Not Starting

```bash
# View backend logs
docker-compose logs backend

# Common issues:
# 1. Database not ready - wait 30 seconds
# 2. Port conflict - change port
# 3. Migration error - check logs
```

### Issue: Frontend Not Loading

```bash
# View frontend logs
docker-compose logs frontend

# Rebuild frontend
docker-compose up -d --build frontend

# Check API connection
curl http://localhost:8000/api/auth/login
```

### Issue: Cannot Login

1. Verify admin user exists:
   ```bash
   docker-compose exec backend python create_admin.py
   ```

2. Check credentials:
   - Login: `admin`
   - Password: `Admin123!`

3. Clear browser cache and localStorage

4. Check backend logs for auth errors:
   ```bash
   docker-compose logs backend | grep -i error
   ```

## 📊 Monitoring

### Resource Usage

```bash
# View container stats
docker stats

# View disk usage
docker system df
```

### Health Checks

```bash
# Check database health
docker-compose exec db pg_isready -U postgres

# Check backend health
curl http://localhost:8000/docs

# Check frontend health
curl http://localhost:5173
```

## 🔐 Security

### Change Default Passwords

#### Admin Password

```bash
# Login to frontend
# Go to Profile > Change Password
```

#### Database Password

Edit `docker-compose.yml`:
```yaml
services:
  db:
    environment:
      POSTGRES_PASSWORD: your-secure-password
  
  backend:
    environment:
      DATABASE_URL: postgresql://postgres:your-secure-password@db:5432/university_db
```

#### JWT Secret Key

Edit `backend/.env`:
```env
SECRET_KEY=generate-a-strong-random-key-here
```

Generate secure key:
```bash
openssl rand -hex 32
```

## 🚀 Production Deployment

### Build Production Images

```bash
# Build all services
docker-compose build

# Tag images
docker tag university_backend:latest myregistry/university-backend:v1.0
docker tag university_frontend:latest myregistry/university-frontend:v1.0

# Push to registry
docker push myregistry/university-backend:v1.0
docker push myregistry/university-frontend:v1.0
```

### Production Considerations

1. **Use HTTPS**: Set up SSL/TLS certificates
2. **Strong Passwords**: Change all default passwords
3. **Environment Variables**: Use secrets management
4. **Database Backups**: Set up automated backups
5. **Monitoring**: Use logging and monitoring tools
6. **Reverse Proxy**: Use Nginx or Traefik
7. **Resource Limits**: Set memory and CPU limits

## 📚 Next Steps

1. ✅ Platform running
2. ✅ Admin user created
3. ➡️ Create departments and specialties
4. ➡️ Import students via CSV
5. ➡️ Import teachers via CSV
6. ➡️ Create schedules
7. ➡️ Track absences
8. ➡️ Use messaging system

## 📖 Documentation

- [Backend API Documentation](API.md)
- [Backend README](backend/README.md)
- [Frontend README](frontend/README.md)
- [Project Summary](PROJECT-SUMMARY.md)
- [Quick Reference](QUICK-REFERENCE.md)

## 🆘 Getting Help

1. Check logs: `docker-compose logs [service]`
2. View API docs: http://localhost:8000/docs
3. Check troubleshooting section above
4. Review error messages carefully

## 📝 Useful Commands Cheat Sheet

```bash
# Start everything
docker-compose up -d

# Stop everything
docker-compose down

# View logs
docker-compose logs -f [service]

# Restart service
docker-compose restart [service]

# Rebuild and start
docker-compose up -d --build

# Execute command in container
docker-compose exec [service] [command]

# Access backend shell
docker-compose exec backend bash

# Access database
docker-compose exec db psql -U postgres university_db

# Create admin user
docker-compose exec backend python create_admin.py

# Run migrations
docker-compose exec backend alembic upgrade head
```

---

**🎓 Happy University Managing! 📚**
