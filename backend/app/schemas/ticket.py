"""Ticket request/response schemas"""
from pydantic import BaseModel
from datetime import datetime
from app.models.ticket import TicketStatus, TicketPriority

class TicketCreate(BaseModel):
    """Ticket creation schema"""
    title: str
    description: str | None = None
    status: TicketStatus = TicketStatus.OPEN
    priority: TicketPriority = TicketPriority.MEDIUM
    assignee_id: int | None = None

class TicketResponse(BaseModel):
    """Ticket response schema"""
    id: int
    title: str
    description: str | None
    status: TicketStatus
    priority: TicketPriority
    creator_id: int
    assignee_id: int | None
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True
