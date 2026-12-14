from dataclasses import dataclass, field
from domain.enums.onboarding_status import OnboardingStatus


@dataclass
class OnboardingDecision:
    status: OnboardingStatus
    reasons: list[str] = field(default_factory=list)
    proposed_actions: list[str] = field(default_factory=list)