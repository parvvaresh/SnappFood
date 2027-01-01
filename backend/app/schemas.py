from typing import Annotated, Literal

from pydantic import BaseModel, Field, StringConstraints

CommentText = Annotated[
    str, StringConstraints(strip_whitespace=True, min_length=1, max_length=5000)
]


class PredictRequest(BaseModel):
    text: CommentText


class PredictResponse(BaseModel):
    label: Literal["HAPPY", "SAD"]
    score: float = Field(ge=0, le=1, description="Probability that the comment is negative")


class HealthResponse(BaseModel):
    status: Literal["ok"] = "ok"
