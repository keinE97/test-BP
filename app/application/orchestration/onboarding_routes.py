from typing import Literal

from app.application.orchestration.onboarding_state import (
    OnboardingState
)
from app.domain.enums.onboarding_status import OnboardingStatus


def route_after_evaluation(
    state: OnboardingState
) -> Literal["documentation", "mitigation"]:

    decision = state.get("decision")

    if (
        decision is not None
        and decision.status == OnboardingStatus.APPROVED
        and not state.get("errors")
    ):
        return "documentation"

    return "mitigation"


def route_after_documentation(
    state: OnboardingState
) -> Literal["response", "mitigation"]:

    if state.get("documentation") is None:
        return "mitigation"

    if state.get("errors"):
        return "mitigation"

    return "response"