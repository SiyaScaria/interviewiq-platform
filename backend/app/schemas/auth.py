from pydantic import BaseModel, EmailStr

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"

class TokenData(BaseModel):
    user_id: str | None = None

class UserCreate(BaseModel):
    email: EmailStr
    password: str
    full_name: str
