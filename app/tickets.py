from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db import get_session
from app.models import AuditEvent, Ticket, User
from app.schemas import TicketCreate, TicketRead

router = APIRouter(prefix="/tickets", tags=["tickets"])

DbSession = Annotated[Session, Depends(get_session)]


@router.post("", response_model=TicketRead, status_code=201)
def create_ticket(data: TicketCreate, session: DbSession) -> Ticket:
    user = session.scalar(select(User).where(User.email == data.requester_email))
    if user is None:
        raise HTTPException(status_code=404, detail="requester not found")

    ticket = Ticket(
        requester_id=user.id, title=data.title, description=data.description
    )
    session.add(ticket)
    session.flush()  # sends the ticket to Postgres so that it gets an id

    session.add(
        AuditEvent(ticket_id=ticket.id, actor=user.email, action="ticket_created")
    )
    session.commit()  # saves the ticket and the audit event together
    return ticket


@router.get("/{ticket_id}", response_model=TicketRead)
def get_ticket(ticket_id: int, session: DbSession) -> Ticket:
    ticket = session.get(Ticket, ticket_id)
    if ticket is None:
        raise HTTPException(status_code=404, detail="ticket not found")
    return ticket
