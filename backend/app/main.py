from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from loguru import logger
import sys

from app.config import get_settings
from app.database import verify_db_connection, engine, Base
from app.api.routes import router

settings = get_settings()

logger.remove()
logger.add(sys.stdout,
           format="{time:YYYY-MM-DD HH:mm:ss} | {level} | {message}",
           level="INFO")


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info(f"Starting {settings.APP_NAME} v{settings.VERSION}")
    verify_db_connection()
    Base.metadata.create_all(bind=engine)   # creates tables if they don't exist
    logger.info("Database tables verified")
    yield
    logger.info("Shutting down")


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.VERSION,
    description="Healthcare e-commerce REST API — medicines, supplements, devices",
    docs_url="/docs",
    redoc_url="/redoc",
    lifespan=lifespan,
)

# CORS
origins = [o.strip() for o in settings.CORS_ORIGINS.split(",")]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# All business routes under /api
app.include_router(router, prefix="/api")


# Root health — used by Docker HEALTHCHECK (no /api prefix)
@app.get("/health")
def root_health():
    return {"status": "ok", "version": settings.VERSION}
