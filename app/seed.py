from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db import engine
from app.models import User

DEMO_USERS = [
    ("asha@example.com", "Asha Employee", "employee"),
    ("ravi@example.com", "Ravi Approver", "approver"),
    ("meera@example.com", "Meera Admin", "admin"),
]


def main() -> None:
    with Session(engine) as session:
        for email, name, role in DEMO_USERS:
            if session.scalar(select(User).where(User.email == email)) is None:
                session.add(User(email=email, name=name, role=role))
                print(f"added {email}")
            else:
                print(f"already exists {email}")
        session.commit()


if __name__ == "__main__":
    main()
