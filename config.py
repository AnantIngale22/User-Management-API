import os
from typing import Optional


class Settings:
    """Application configuration settings."""
    
    # Database
    DATABASE_URL: str = os.getenv(
        "DATABASE_URL", 
        "postgresql+asyncpg://anantingale:adminS@localhost/user_management"
    )
    SYNC_DATABASE_URL: str = os.getenv(
        "SYNC_DATABASE_URL", 
        "postgresql+psycopg2://anantingale@localhost/user_management"
    )
    
    # Security
    SECRET_KEY: str = os.getenv(
        "SECRET_KEY", 
        "your-secret-key-change-in-production"
    )
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "30"))
    
    # File Upload
    MAX_FILE_SIZE: int = 5 * 1024 * 1024  # 5MB
    ALLOWED_EXTENSIONS: set = {".jpg", ".jpeg", ".png"}
    UPLOAD_DIR: str = "uploads"
    
    # API
    API_TITLE: str = "User Management API"
    API_DESCRIPTION: str = "A comprehensive user management system with authentication and authorization"
    API_VERSION: str = "1.0.0"


settings = Settings()