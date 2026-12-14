import pytest

from app.domain.policies.onboarding_policies import OnboardingPolicy
from app.domain.entities.identity_result import IdentityResult
from app.domain.entities.risk_result import RiskResult
from app.domain.enums.risk_level import RiskLevel
from app.domain.enums.onboarding_status import OnboardingStatus


@pytest.mark.parametrize(
    "verified, confidence, risk_level, expected_status",
    [
        (True, 0.95, RiskLevel.LOW, OnboardingStatus.APPROVED),
        (True, 0.80, RiskLevel.LOW, OnboardingStatus.APPROVED),
        (True, 0.79, RiskLevel.LOW, OnboardingStatus.MANUAL_REVIEW),
        (False, 0.95, RiskLevel.LOW, OnboardingStatus.MANUAL_REVIEW),
        (True, 0.95, RiskLevel.HIGH, OnboardingStatus.MANUAL_REVIEW),
        (True, 0.95, RiskLevel.MEDIUM, OnboardingStatus.MANUAL_REVIEW),
        (False, 0.50, RiskLevel.HIGH, OnboardingStatus.MANUAL_REVIEW),
    ]
)
def test_onboarding_policy(
    verified,
    confidence,
    risk_level,
    expected_status
):
    policy = OnboardingPolicy()

    identity = IdentityResult(
        verified=verified,
        confidence=confidence
    )

    risk = RiskResult(
        risk_level=risk_level
    )

    result = policy.evaluate(identity, risk)

    assert result.status == expected_status