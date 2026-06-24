# Copilot Custom Instructions for Ticket Boy

This is a full-stack ticketing system (Jira/Zendesk-like) being built with:

**Backend:** FastAPI (Python), PostgreSQL, Redis, Alembic (migrations)
**Frontend:** React 18, TypeScript, Vite
**Architecture:** Monorepo (backend + frontend in single repo)
**Containerization:** Docker Compose (development)

## Project Structure

```
ticket-boy/
├── backend/          # FastAPI application
├── frontend/         # React application  
├── docker/           # Docker configuration
├── README.md         # Main project documentation
└── .env.example      # Environment template
```

## Key Commands

### Backend Development
```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

### Frontend Development
```bash
cd frontend
npm install
npm run dev
```

### Docker (Recommended)
```bash
docker-compose -f docker/docker-compose.yml up --build
```

## Development Guidelines

- Use FastAPI async patterns for backend endpoints
- Follow REST API conventions for endpoints
- Keep database models separate from Pydantic schemas
- Use environment variables for configuration
- Write tests for new features
- Follow TypeScript strict mode in frontend

## Current Status

**Phase:** Early Development (MVP Setup)
- ✅ Project structure scaffolded
- ✅ Backend: Database models, core auth framework
- ✅ Frontend: Basic React setup with Vite
- ✅ Docker: Compose configuration ready
- ⏳ Next: Implement user authentication endpoints
