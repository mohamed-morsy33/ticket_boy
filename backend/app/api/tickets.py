"""Ticket endpoints"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.database import get_db
from app.schemas.ticket import TicketCreate, TicketResponse

router = APIRouter()

@router.post("", response_model=TicketResponse)
async def create_ticket(ticket: TicketCreate, db: AsyncSession = Depends(get_db)):
    """Create a new ticket"""
    # TODO: Implement create ticket
    raise HTTPException(status_code=501, detail="Not implemented yet")

@router.get("/{ticket_id}", response_model=TicketResponse)
async def get_ticket(ticket_id: int, db: AsyncSession = Depends(get_db)):
    """Get ticket by ID"""
    # TODO: Implement get ticket
    raise HTTPException(status_code=501, detail="Not implemented yet")

@router.get("", response_model=list[TicketResponse])
async def list_tickets(skip: int = 0, limit: int = 100, db: AsyncSession = Depends(get_db)):
    """List all tickets with pagination"""
    # TODO: Implement list tickets
    raise HTTPException(status_code=501, detail="Not implemented yet")
