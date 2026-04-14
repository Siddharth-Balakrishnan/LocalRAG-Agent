from sqlalchemy.orm import Session as DBSessionType
from backend.db.schemas import Message

def add_message(session_id: str, role: str, content: str, db: DBSessionType):
    msg = Message(session_id=session_id, role=role, content=content)
    db.add(msg)
    db.commit()
    db.refresh(msg)
    return msg

def get_history(session_id: str, db: DBSessionType):
    messages = db.query(Message).filter(Message.session_id == session_id).order_by(Message.timestamp).all()
    return [{"role": m.role, "content": m.content} for m in messages]
