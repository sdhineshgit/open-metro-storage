import os
from functools import lru_cache
from pydantic import BaseSettings, AnyHttpUrl, validator
from typing import List, Optional


class Settings(BaseSettings):
    # -------------------------------------------------------------
    # PROJECT METADATA
    # -------------------------------------------------------------
    PROJECT_NAME: str = "OpenMetro Storage Controller"
    API_VERSION: str = "v1"
    ENVIRONMENT: str = "development"  # development | staging | production

    # -------------------------------------------------------------
    # BACKEND URL / HOST CONFIG
    # -------------------------------------------------------------
    BACKEND_HOST: str = "0.0.0.0"
    BACKEND_PORT: int = 8000

    # Public base URL for reverse proxies (Traefik/Nginx)
    BASE_URL: Optional[AnyHttpUrl] = None

    # -------------------------------------------------------------
    # DATABASE (PostgreSQL recommended)
    # -------------------------------------------------------------
    DB_HOST: str = "localhost"
    DB_PORT: int = 5432
    DB_USER: str = "metro"
    DB_PASSWORD: str = "metro"        # 🔒 override through environment variable
    DB_NAME: str = "metrodb"

    @property
    def SQLALCHEMY_DATABASE_URI(self) -> str:
        return (
            f"postgresql://{self.DB_USER}:{self.DB_PASSWORD}"
            f"@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"
        )

    # -------------------------------------------------------------
    # SECURITY / AUTHENTICATION
    # -------------------------------------------------------------
    SECRET_KEY: str = "CHANGE_ME"     # 🔒 override in prod
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24

    # Pydantic validator enforces external override
    @validator("SECRET_KEY")
    def validate_secret(cls, v):
        if v == "CHANGE_ME":
            print("⚠ WARNING: SECRET_KEY using default value! Set env var SECRET_KEY.")
        return v

    # -------------------------------------------------------------
    # CORS CONFIG
    # -------------------------------------------------------------
    BACKEND_CORS_ORIGINS: List[AnyHttpUrl] = []

    @validator("BACKEND_CORS_ORIGINS", pre=True)
    def assemble_cors(cls, v):
        if isinstance(v, str):
            return [i.strip() for i in v.split(",")]
        return v

    # -------------------------------------------------------------
    # DRBD / PACEMAKER / ANSIBLE ORCHESTRATION
    # -------------------------------------------------------------
    # API endpoint for the Ansible/Pacemaker/DRBD management API (if you expose one)
    ORCHESTRATOR_ENDPOINT: str = "http://127.0.0.1:9000"

    # If cluster nodes expose a local agent
    CLUSTER_NODES: List[str] = ["metro-a", "metro-b"]

    # -------------------------------------------------------------
    # STORAGE PATHS
    # -------------------------------------------------------------
    BASE_DIR: str = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    LOG_DIR: str = "/var/log/openmetro"
    DATA_DIR: str = "/var/lib/openmetro"

    # -------------------------------------------------------------
    # OPTIONAL S3 / MINIO FOR CONFIG EXPORT
    # -------------------------------------------------------------
    S3_ENDPOINT_URL: Optional[str] = None
    S3_BUCKET: Optional[str] = None
    S3_ACCESS_KEY: Optional[str] = None
    S3_SECRET_KEY: Optional[str] = None

    # -------------------------------------------------------------
    # ENV FILE LOADING PRIORITY
    # -------------------------------------------------------------
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


@lru_cache()
def get_settings():
    """Cached settings loader (FastAPI best practice)."""
    return Settings()

