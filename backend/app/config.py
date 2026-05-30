from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    APP_NAME: str = "HealthCart API"
    VERSION:  str = "1.0.0"
    DEBUG:    bool = False
    SECRET_KEY: str = "change-this-in-production-min-32-chars!!"
    ALGORITHM:  str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60
    REFRESH_TOKEN_EXPIRE_DAYS:   int = 7

    DB_HOST:     str  = "db"
    DB_PORT:     int  = 3306
    DB_NAME:     str  = "healthcartdb"
    DB_USER:     str  = "healthuser"
    DB_PASSWORD: str  = "healthpassword"
    DB_SSL:      bool = False

    CORS_ORIGINS: str = "*"

    @property
    def DATABASE_URL(self) -> str:
        ssl = "?ssl_ca=/etc/ssl/certs/ca-certificates.crt" if self.DB_SSL else ""
        return (f"mysql+pymysql://{self.DB_USER}:{self.DB_PASSWORD}"
                f"@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}{ssl}")

    class Config:
        env_file = ".env"
        case_sensitive = True


@lru_cache
def get_settings() -> Settings:
    return Settings()
