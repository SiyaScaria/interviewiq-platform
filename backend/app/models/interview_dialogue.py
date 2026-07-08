import uuid
from sqlalchemy import Column, String, Text, DateTime, func, Numeric, ForeignKey
from .base import Base

class InterviewDialogue(Base):
    __tablename__ = "interview_dialogues"
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    session_id = Column(String, ForeignKey("interview_sessions.id"), nullable=False)
    question_text = Column(Text, nullable=False)
    answer_text = Column(Text)
    audio_url = Column(Text)
    evaluation_score = Column(Numeric(4, 2))
    evaluation_rationale = Column(Text)
    timestamp = Column(DateTime(timezone=True), server_default=func.now())
