from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "Banking System API"
    API_V1_STR: str = "/api/v1"
    SECRET_KEY: str = "supersecretkey"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    DATABASE_URL: str = "sqlite:///./banking.db"
    REDIS_URL: str = "redis://localhost:6379/0"
    # The admin account is created at startup when ADMIN_PASSWORD is set.
    ADMIN_EMAIL: str = "admin@securebank.com"
    ADMIN_PASSWORD: str = ""
    # When set, admin login also needs this code.
    ADMIN_CODE: str = ""

    class Config:
        env_file = ".env"

settings = Settings()
