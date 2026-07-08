from pydantic_settings import BaseSettings
from pydantic import Field, AnyUrl

class Settings(BaseSettings):
    # General
    PORT: int = Field(8000, env="PORT")
    FRONTEND_URL: AnyUrl = Field("http://localhost:3000", env="FRONTEND_URL")

    # Database
    DATABASE_URL: str = Field("postgresql://interviewiq:interviewiq@db:5432/interviewiq", env="DATABASE_URL")

    # Security
    JWT_SECRET_KEY: str = Field("supersecretjwtkey", env="JWT_SECRET_KEY")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60
    ALGORITHM: str = "HS256"

    # External AI services (default to OpenAI)
    OPENAI_API_KEY: str = Field(None, env="OPENAI_API_KEY")
    GEMINI_API_KEY: str = Field(None, env="GEMINI_API_KEY")

    class Config:
        env_file = ".env"
        case_sensitive = True

settings = Settings()
