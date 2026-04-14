from sqlalchemy.orm import Session as DBSessionType
from backend.db.schemas import Session

def get_session(session_id: str, db: DBSessionType):
    return db.query(Session).filter(Session.id == session_id).first()
