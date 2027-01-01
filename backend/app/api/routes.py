from typing import Annotated

from fastapi import APIRouter, Depends, Request

from app.schemas import HealthResponse, PredictRequest, PredictResponse
from app.services.sentiment import SentimentService

router = APIRouter(prefix="/api")


def get_sentiment_service(request: Request) -> SentimentService:
    return request.app.state.sentiment_service


@router.get("/health")
def health() -> HealthResponse:
    return HealthResponse()


# Plain `def`: inference is CPU-bound, so FastAPI runs it in its thread pool.
@router.post("/predict")
def predict(
    body: PredictRequest,
    service: Annotated[SentimentService, Depends(get_sentiment_service)],
) -> PredictResponse:
    label, score = service.predict(body.text)
    return PredictResponse(label=label, score=score)
