from sqlalchemy.orm import Session
from .models import Message

def save_message(db: Session, user_id: str, role: str, content: str):
    msg = Message(user_id=user_id, role=role, content=content)
    db.add(msg)
    db.commit()

def get_conversation(db: Session, user_id: str, limit: int = 10):
    return (
        db.query(Message)
        .filter(Message.user_id == user_id)
        .order_by(Message.id.desc())
        .limit(limit)
        .all()
    )