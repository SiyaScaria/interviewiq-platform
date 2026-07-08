from fastapi import APIRouter

router = APIRouter()

# Include sub-routers
from .auth import router as auth_router
# Future imports: user, resume, interview, analytics
router.include_router(auth_router, prefix="/auth")
# router.include_router(user.router, prefix="/users")
# router.include_router(resume.router, prefix="/resumes")
# router.include_router(interview.router, prefix="/interviews")
# router.include_router(analytics.router, prefix="/analytics")
