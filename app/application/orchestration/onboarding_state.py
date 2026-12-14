from typing import TypedDict, Annotated
from operator import add

from app.domain.entities.client import Client
from app.domain.entities.identity_result import IdentityResult
from app.domain.entities.risk_result import RiskResult
from app.domain.entities.documentation_result import (
    DocumentationResult
)
from app.domain.entities.onboarding_decision import (
    OnboardingDecision
)


class AgentError(TypedDict):
    agent: str
    error_type: str
    message: str


class OnboardingState(TypedDict, total=False):

    request_id: str

    client: Client

    identity: IdentityResult | None

    risk: RiskResult | None

    documentation: DocumentationResult | None

    decision: OnboardingDecision | None

    errors: Annotated[list[AgentError], add]

    response: str