from fastapi import APIRouter, Depends, WebSocket, WebSocketDisconnect
from sqlalchemy.ext.asyncio import AsyncSession
from ..core.database import get_db
from ..models.interview import InterviewSession
from ..models.interview_dialogue import InterviewDialogue
import uuid

router = APIRouter()

@router.websocket("/ws/{session_id}")
async def interview_ws(session_id: str, websocket: WebSocket, db: AsyncSession = Depends(get_db)):
    await websocket.accept()
    # Placeholder: simply echo messages back with a dummy evaluation
    try:
        while True:
            data = await websocket.receive_text()
            # In real implementation, process with LLM and store dialogue
            await websocket.send_text(f"Echo: {data}")
    except WebSocketDisconnect:
        await websocket.close()
