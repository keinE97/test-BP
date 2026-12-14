from domain.entities.identity_result import IdentityResult
from domain.entities.risk_result import RiskResult
from domain.entities.onboarding_decision import OnboardingDecision
from domain.enums.onboarding_status import OnboardingStatus
from domain.enums.risk_level import RiskLevel


class OnboardingPolicy:

    MIN_IDENTITY_CONFIDENCE = 0.8

    def evaluate(
        self,
        identity: IdentityResult,
        risk: RiskResult
    ) -> OnboardingDecision:

        reasons = []
        actions = []

        if identity.confidence < self.MIN_IDENTITY_CONFIDENCE:
            reasons.append(
                "Confianza de identidad inferior al umbral permitido"
            )
            actions.append(
                "Escalar la validación de identidad a un analista"
            )

        if not identity.verified:
            reasons.append(
                "No fue posible verificar la identidad"
            )
            actions.append(
                "Solicitar una nueva verificación documental"
            )

        if risk.risk_level == RiskLevel.HIGH:
            reasons.append(
                "Cliente identificado con nivel de riesgo alto"
            )
            actions.append(
                "Escalar el caso al área de cumplimiento"
            )

        elif risk.risk_level == RiskLevel.MEDIUM:
            reasons.append(
                "Cliente identificado con nivel de riesgo medio"
            )
            actions.append(
                "Realizar una evaluación complementaria de riesgo"
            )

        if reasons:
            return OnboardingDecision(
                status=OnboardingStatus.MANUAL_REVIEW,
                reasons=reasons,
                proposed_actions=actions
            )

        return OnboardingDecision(
            status=OnboardingStatus.APPROVED,
            reasons=[
                "Verificación de identidad y riesgo satisfactorias"
            ],
            proposed_actions=[
                "Continuar con la preparación de documentación"
            ]
        )