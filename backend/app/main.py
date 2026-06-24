"""
FastAPI application entry point
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

from app.core.config import settings
from app.core.database import init_db
from app.api import router

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Lifespan context for startup/shutdown events"""
    # Startup
    print("Starting Ticket Boy API...")
    await init_db()
    yield
    # Shutdown
    print("Shutting down Ticket Boy API...")

# Create FastAPI application
app = FastAPI(
    title=settings.APP_TITLE,
    description="A practical ticketing system API",
    version=settings.APP_VERSION,
    lifespan=lifespan
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API routes
app.include_router(router.api_router, prefix="/api/v1")

# Health check endpoint
@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "version": settings.APP_VERSION}

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Welcome to Ticket Boy API",
        "version": settings.APP_VERSION,
        "docs": "/docs"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=settings.DEBUG
    )
