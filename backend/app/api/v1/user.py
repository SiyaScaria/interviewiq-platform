from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, update
from ...core.database import get_db
from ...models.user import User
from ...schemas.auth import UserCreate
from ...core.security import get_password_hash, get_current_user

router = APIRouter()

@router.get("/me", response_model=UserCreate)
async def read_current_user(current_user: User = Depends(get_current_user)):
    # Return masked user data
    return UserCreate(
        email=current_user.email,
        password="********",
        full_name=current_user.full_name,
    )

@router.put("/me", response_model=UserCreate)
async def update_current_user(
    update_data: UserCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    stmt = (
        update(User)
        .where(User.id == current_user.id)
        .values(
            email=update_data.email,
            full_name=update_data.full_name,
            hashed_password=get_password_hash(update_data.password)
            if update_data.password
            else current_user.hashed_password,
        )
        .execution_options(synchronize_session="fetch")
    )
    await db.execute(stmt)
    await db.commit()
    result = await db.execute(select(User).where(User.id == current_user.id))
    user = result.scalar_one()
    return UserCreate(
        email=user.email,
        password="********",
        full_name=user.full_name,
    )
