import uuid
from sqlalchemy import Column, String, DateTime, func, Boolean, Numeric, JSON, Text, ForeignKey
from .base import Base

class InterviewSession(Base):
    __tablename__ = "interview_sessions"
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(String, ForeignKey("users.id"), nullable=False)
    role_target = Column(String(100), nullable=False)
    difficulty_level = Column(String(50), nullable=False)
    is_completed = Column(Boolean, default=False)
    overall_score = Column(Numeric(4, 2))
    communication_score = Column(Numeric(4, 2))
    technical_score = Column(Numeric(4, 2))
    confidence_score = Column(Numeric(4, 2))
    feedback_summary = Column(Text)
    roadmap_suggestions = Column(JSON)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
