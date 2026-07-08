import uuid
from sqlalchemy import Column, String, Integer, JSON, Text, DateTime, func, ForeignKey
from .base import Base

class Resume(Base):
    __tablename__ = "resumes"
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(String, ForeignKey("users.id"), nullable=False)
    ats_score = Column(Integer, nullable=False)
    skills = Column(JSON, nullable=False)
    missing_skills = Column(JSON, nullable=False)
    suggestions = Column(Text, nullable=False)
    raw_text = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
