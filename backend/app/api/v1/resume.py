from fastapi import APIRouter, Depends, File, UploadFile, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from ..schemas.resume import ResumeCreate
from ...models.resume import Resume
from ...core.database import get_db
import uuid

router = APIRouter()

@router.post("/upload", response_model=dict)
async def upload_resume(file: UploadFile = File(...), db: AsyncSession = Depends(get_db)):
    # Simple placeholder: read file contents, store raw text (real implementation would parse PDF)
    content = await file.read()
    if not content:
        raise HTTPException(status_code=400, detail="Empty file")
    # Dummy ATS score and skill extraction
    dummy_resume = Resume(
        id=str(uuid.uuid4()),
        user_id="placeholder-user-id",
        ats_score=75,
        skills=["Python", "FastAPI"],
        missing_skills=["Docker"],
        suggestions="Consider adding containerization experience.",
        raw_text=content.decode(errors="ignore"),
    )
    db.add(dummy_resume)
    await db.commit()
    return {"id": dummy_resume.id, "detail": "Resume uploaded and processed"}
