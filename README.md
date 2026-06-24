# Ticket Boy

A modern, practical ticketing system similar to Jira, Zendesk, and GLPI. Built with FastAPI, React, PostgreSQL, and deployed with Docker.

## Features (Planned)

- **Ticket Management**: CRUD operations, custom fields, status workflows
- **User Management**: Role-based access control (RBAC), teams, permissions
- **Automation**: Rules engine, auto-assignment, SLA tracking
- **Collaboration**: Comments, mentions, activity timeline, email integration
- **Analytics**: Dashboards, custom reports, advanced search
- **Integration**: REST API, webhooks, third-party integrations

## Tech Stack

- **Frontend**: React 18 + TypeScript + Vite
- **Backend**: FastAPI + Python 3.11
- **Database**: PostgreSQL
- **Cache**: Redis
- **Message Queue**: RabbitMQ (optional)
- **Containerization**: Docker + Docker Compose
- **Authentication**: JWT + OAuth 2.0

## Quick Start

### Prerequisites
- Docker & Docker Compose (recommended)
- Or: Python 3.11+, Node.js 18+, PostgreSQL 14+

### With Docker (Recommended)
```bash
docker-compose -f docker/docker-compose.yml up --build
```

- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/docs

### Manual Setup

#### Backend
```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
alembic upgrade head
uvicorn app.main:app --reload
```

#### Frontend
```bash
cd frontend
npm install
npm run dev
```
