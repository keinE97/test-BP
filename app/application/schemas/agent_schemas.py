from typing import Literal
from pydantic import BaseModel, Field, ConfigDict


class IdentityOutput(BaseModel):

    model_config = ConfigDict(strict=True)

    verified: bool
    confidence: float = Field(ge=0, le=1)


class RiskOutput(BaseModel):

    model_config = ConfigDict(strict=True)

    risk_level: Literal["low", "medium", "high"]
    matches: list[dict]


class DocumentationOutput(BaseModel):

    model_config = ConfigDict(strict=True)

    required_documents: list[str] = Field(min_length=1)