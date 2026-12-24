from sqlalchemy import select

from app.models import AuditEvent

VALID_TICKET = {
    "requester_email": "test.user@example.com",
    "title": "Password reset",
    "description": "I am locked out of my laptop.",
}


def test_create_then_read_ticket(client):
    created = client.post("/tickets", json=VALID_TICKET)
    assert created.status_code == 201
    assert created.json()["status"] == "open"

    fetched = client.get(f"/tickets/{created.json()['id']}")
    assert fetched.status_code == 200
    assert fetched.json() == created.json()


def test_creating_ticket_writes_audit_event(client, session):
    ticket_id = client.post("/tickets", json=VALID_TICKET).json()["id"]
    event = session.scalar(select(AuditEvent).where(AuditEvent.ticket_id == ticket_id))
    assert event.action == "ticket_created"
    assert event.actor == "test.user@example.com"


def test_unknown_requester_is_rejected(client):
    ticket = VALID_TICKET | {"requester_email": "nobody@example.com"}
    assert client.post("/tickets", json=ticket).status_code == 404


def test_empty_title_is_rejected(client):
    ticket = VALID_TICKET | {"title": "   "}
    assert client.post("/tickets", json=ticket).status_code == 422


def test_missing_ticket_returns_404(client):
    assert client.get("/tickets/999999999").status_code == 404
