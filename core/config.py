from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "SaaS Automation API"
    VERSION: str = "1.0.0"
    API_V1_STR: str = "/api/v1"
    
    # Use SQLite for plug-and-play simplicity. Easily swappable to PostgreSQL.
    DATABASE_URL: str = "sqlite:///./saas_automation.db"

    class Config:
        case_sensitive = True

settings = Settings()
