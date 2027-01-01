from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes import router
from app.core.config import settings
from app.services.sentiment import SentimentService


@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.sentiment_service = SentimentService(
        settings.model_path, settings.tokenizer_path
    )
    yield


app = FastAPI(title="SnappFood Sentiment API", lifespan=lifespan)

if settings.cors_origins:
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins,
        allow_methods=["GET", "POST"],
        allow_headers=["Content-Type"],
    )

app.include_router(router)
