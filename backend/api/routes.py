from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session
from backend.db.postgres import get_db
from backend.db.schemas import Session as DBSession, User
from backend.agent.executor import execute_query

router = APIRouter()

class CreateSessionRequest(BaseModel):
    user_id: str

class ChatRequest(BaseModel):
    session_id: str
    query: str

@router.post("/session/create")
def create_session(req: CreateSessionRequest, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == req.user_id).first()
    if not user:
        user = User(id=req.user_id, username=f"user_{req.user_id}")
        db.add(user)
        db.commit()
    
    new_session = DBSession(user_id=req.user_id)
    db.add(new_session)
    db.commit()
    db.refresh(new_session)
    return {"session_id": new_session.id}

@router.post("/chat")
def chat(req: ChatRequest, db: Session = Depends(get_db)):
    session = db.query(DBSession).filter(DBSession.id == req.session_id).first()
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")
    
    response = execute_query(req.session_id, req.query, db)
    return {"response": response}
