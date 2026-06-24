# Quick Start Guide for Ticket Boy

## Option 1: Using Docker Compose (Recommended)

### Prerequisites
- Docker & Docker Compose installed
- ~2GB disk space for containers

### Steps
```bash
cd ticket-boy
docker-compose -f docker/docker-compose.yml up --build
```

**Services will be available at:**
- 🌐 Frontend: http://localhost:3000
- 📚 Backend API: http://localhost:8000
- 📖 API Docs: http://localhost:8000/docs
- 🔧 Database: localhost:5432
- 💾 Cache: localhost:6379

**To stop services:**
```bash
docker-compose -f docker/docker-compose.yml down
```

**To view logs:**
```bash
docker-compose -f docker/docker-compose.yml logs -f [service-name]
# Example: docker-compose -f docker/docker-compose.yml logs -f api
```

---

## Option 2: Manual Setup

### Backend Setup
```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Setup database
# Make sure PostgreSQL is running on localhost:5432
alembic upgrade head

# Run development server
uvicorn app.main:app --reload
```

**Backend will run at:** http://localhost:8000

### Frontend Setup (In a new terminal)
```bash
cd frontend

# Install dependencies
npm install

# Run development server
npm run dev
```

**Frontend will run at:** http://localhost:3000

### Database Setup (If not using Docker)
```bash
# Create PostgreSQL database
createdb ticket_boy

# Run migrations
cd backend
alembic upgrade head
```

### Redis Setup (If not using Docker)
```bash
# Install Redis (macOS with Homebrew)
brew install redis
redis-server

# Or use Docker just for Redis
docker run -d -p 6379:6379 redis:7-alpine
```

---

## Configuration

### Environment Variables

Copy `.env.example` to `.env` and update:

```bash
# Database (change password in production!)
DATABASE_URL=postgresql://ticket_boy:password@localhost/5432/ticket_boy

# Security
SECRET_KEY=your-super-secret-key

# API
CORS_ORIGINS=http://localhost:3000,http://localhost:5173

# Email (optional)
SMTP_SERVER=smtp.gmail.com
```

---

## API Documentation

Once the backend is running, visit:
- **Interactive Docs:** http://localhost:8000/docs (Swagger UI)
- **Alternative Docs:** http://localhost:8000/redoc (ReDoc)

---

## Testing

### Backend Tests
```bash
cd backend
pytest                 # Run all tests
pytest -v             # Verbose output
pytest --cov          # With coverage
```

### Frontend Tests
```bash
cd frontend
npm run test
```

---

## Development Workflow

### Creating Database Migrations
```bash
cd backend
# Auto-generate migration from model changes
alembic revision --autogenerate -m "Add new field to tickets"

# Review the migration file in alembic/versions/
# Apply it to the database
alembic upgrade head
```

### Code Quality

**Backend:**
```bash
cd backend
black .               # Format code
isort .               # Sort imports
flake8 .              # Check style
mypy .                # Type checking
```

**Frontend:**
```bash
cd frontend
npm run lint          # ESLint
npm run build         # Type check + build
```

---

## Troubleshooting

### Port Already in Use
```bash
# Find process using port 3000 (frontend)
lsof -i :3000    # macOS/Linux
netstat -ano | findstr :3000  # Windows

# Find process using port 8000 (backend)
lsof -i :8000
```

### Database Connection Error
```bash
# Check if PostgreSQL is running
psql -U ticket_boy -d ticket_boy

# If not running, start it
# Docker: docker-compose -f docker/docker-compose.yml up postgres
# macOS: brew services start postgresql
```

### Frontend Can't Connect to API
- Check CORS settings in `.env`
- Ensure backend is running on port 8000
- Check browser console for errors

### Docker Issues
```bash
# Clean up all containers and volumes
docker-compose -f docker/docker-compose.yml down -v

# Rebuild images
docker-compose -f docker/docker-compose.yml build --no-cache

# Restart
docker-compose -f docker/docker-compose.yml up
```

---

## Next Steps

1. ✅ Project setup complete
2. ⏳ Implement authentication endpoints
3. ⏳ Build ticket management CRUD
4. ⏳ Add user and permission system
5. ⏳ Create dashboard UI components
6. ⏳ Build automation rules engine

See [README.md](./README.md) for feature roadmap.
