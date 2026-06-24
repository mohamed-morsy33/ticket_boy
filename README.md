# Ticket Boy

A modern, practical ticketing system similar to Jira, Zendesk, and GLPI. Built with FastAPI, React, PostgreSQL, and deployed with Docker.

## 🎯 Features (Planned)

- **Ticket Management**: CRUD operations, custom fields, status workflows
- **User Management**: Role-based access control (RBAC), teams, permissions
- **Automation**: Rules engine, auto-assignment, SLA tracking
- **Collaboration**: Comments, mentions, activity timeline, email integration
- **Analytics**: Dashboards, custom reports, advanced search
- **Integration**: REST API, webhooks, third-party integrations

## 📦 Tech Stack

- **Frontend**: React 18 + TypeScript + Vite
- **Backend**: FastAPI + Python 3.11
- **Database**: PostgreSQL
- **Cache**: Redis
- **Message Queue**: RabbitMQ (optional)
- **Containerization**: Docker + Docker Compose
- **Authentication**: JWT + OAuth 2.0

## 🚀 Quick Start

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

## 📁 Project Structure

```
ticket-boy/
├── backend/                 # FastAPI application
│   ├── app/
│   │   ├── api/            # API endpoints/routes
│   │   ├── models/         # SQLAlchemy models
│   │   ├── schemas/        # Pydantic request/response schemas
│   │   ├── core/           # Configuration, auth, security
│   │   └── main.py         # FastAPI app entry point
│   ├── alembic/            # Database migrations
│   ├── tests/              # Unit & integration tests
│   ├── requirements.txt    # Python dependencies
│   └── .env.example        # Environment variables template
├── frontend/               # React application
│   ├── src/
│   │   ├── components/     # React components
│   │   ├── pages/          # Page components
│   │   ├── hooks/          # Custom hooks
│   │   ├── services/       # API clients
│   │   ├── types/          # TypeScript type definitions
│   │   └── App.tsx         # Root component
│   ├── package.json        # Node dependencies
│   └── vite.config.ts      # Vite configuration
├── docker/                 # Docker configuration
│   ├── docker-compose.yml
│   ├── Dockerfile.backend
│   └── Dockerfile.frontend
├── docs/                   # Documentation
├── .env.example            # Environment template
└── README.md
```

## 🛠️ Development

### Backend Development
```bash
cd backend
# Run tests
pytest

# Create migration
alembic revision --autogenerate -m "your migration message"

# Upgrade database
alembic upgrade head
```

### Frontend Development
```bash
cd frontend
# Run dev server
npm run dev

# Build
npm run build

# Run tests
npm run test
```

## 🔐 Authentication

The system uses JWT tokens for API authentication and session management for web UI.

- Default admin credentials will be created on first run
- See `.env.example` for configuration

## 📚 API Documentation

Once backend is running, visit `http://localhost:8000/docs` for interactive Swagger UI.

## 🐳 Docker Compose Services

- `web`: React frontend (port 3000)
- `api`: FastAPI backend (port 8000)
- `postgres`: PostgreSQL database (port 5432)
- `redis`: Redis cache (port 6379)

## 📝 Environment Variables

Copy `.env.example` to `.env` and update values:

```bash
# Database
DATABASE_URL=postgresql://user:password@localhost/ticket_boy

# JWT
SECRET_KEY=your-secret-key-here
ALGORITHM=HS256

# CORS
CORS_ORIGINS=http://localhost:3000

# Email (optional)
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
```

## 🤝 Contributing

1. Create a feature branch: `git checkout -b feature/your-feature`
2. Commit changes: `git commit -m 'Add feature'`
3. Push to branch: `git push origin feature/your-feature`
4. Submit a pull request

## 📄 License

MIT License

## 📧 Contact & Support

For issues, questions, or suggestions, please open an issue on GitHub.

---

**Status**: 🚧 Early Development - Phase 1 (MVP)
