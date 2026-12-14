import asyncio
import logging

from app.application.orchestration.onboarding_state import (
    OnboardingState
)

from app.application.agents.identity_agent import IdentityAgent
from app.application.agents.risk_agent import RiskAgent
from app.application.agents.documentation_agent import (
    DocumentationAgent
)
from app.application.agents.response_agent import ResponseAgent

from app.domain.policies.onboarding_policies import OnboardingPolicy
from app.domain.entities.onboarding_decision import (
    OnboardingDecision
)
from app.domain.enums.onboarding_status import OnboardingStatus
from app.domain.exceptions.onboarding_exceptions import (
    AmbiguousResultException
)


logger = logging.getLogger(__name__)


class OnboardingNodes:

    def __init__(
        self,
        identity_agent: IdentityAgent,
        risk_agent: RiskAgent,
        documentation_agent: DocumentationAgent,
        response_agent: ResponseAgent,
        policy: OnboardingPolicy,
        timeout: int = 60
    ):

        self.identity_agent = identity_agent
        self.risk_agent = risk_agent
        self.documentation_agent = documentation_agent
        self.response_agent = response_agent
        self.policy = policy
        self.timeout = timeout

    def _build_error(
        self,
        agent: str,
        exc: Exception
    ) -> dict:

        if isinstance(exc, AmbiguousResultException):
            error_type = "ambiguity"

        elif isinstance(exc, TimeoutError):
            error_type = "timeout"

        else:
            error_type = "technical"

        logger.warning(
            "Agent failure: agent=%s type=%s",
            agent,
            error_type
        )

        return {
            "agent": agent,
            "error_type": error_type,
            "message": f"No fue posible completar {agent}"
        }

    async def identity_node(
        self,
        state: OnboardingState
    ) -> dict:

        try:
            result = await asyncio.wait_for(
                self.identity_agent.execute(state["client"]),
                timeout=self.timeout
            )

            return {"identity": result}

        except Exception as exc:

            return {
                "identity": None,
                "errors": [
                    self._build_error("identity", exc)
                ]
            }

    async def risk_node(
        self,
        state: OnboardingState
    ) -> dict:

        try:
            result = await asyncio.wait_for(
                self.risk_agent.execute(state["client"]),
                timeout=self.timeout
            )

            return {"risk": result}

        except Exception as exc:

            return {
                "risk": None,
                "errors": [
                    self._build_error("risk", exc)
                ]
            }

    def evaluation_node(
        self,
        state: OnboardingState
    ) -> dict:

        identity = state.get("identity")
        risk = state.get("risk")

        if identity is None or risk is None:

            return {
                "decision": OnboardingDecision(
                    status=OnboardingStatus.MANUAL_REVIEW,
                    reasons=[
                        "Verificaciones incompletas"
                    ],
                    proposed_actions=[
                        "Evaluar los errores de verificación"
                    ]
                )
            }

        decision = self.policy.evaluate(identity, risk)

        return {"decision": decision}

    async def documentation_node(
        self,
        state: OnboardingState
    ) -> dict:

        try:
            result = await asyncio.wait_for(
                self.documentation_agent.execute(
                    state["client"]
                ),
                timeout=self.timeout
            )

            return {"documentation": result}

        except Exception as exc:

            return {
                "documentation": None,
                "errors": [
                    self._build_error("documentation", exc)
                ]
            }

    def mitigation_node(
        self,
        state: OnboardingState
    ) -> dict:

        decision = state["decision"]

        reasons = list(decision.reasons)
        actions = list(decision.proposed_actions)

        solutions = {
            "identity":
                "Solicitar una validación alternativa de identidad",

            "risk":
                "Solicitar revisión al área de cumplimiento",

            "documentation":
                "Consultar los requisitos con un especialista"
        }

        errors = state.get("errors", [])

        for error in errors:

            reasons.append(error["message"])

            solution = solutions.get(
                error["agent"],
                "Solicitar revisión manual"
            )

            actions.append(solution)

        if errors:
            status = OnboardingStatus.MANUAL_REVIEW
        else:
            status = decision.status

        return {
            "decision": OnboardingDecision(
                status=status,
                reasons=list(dict.fromkeys(reasons)),
                proposed_actions=list(dict.fromkeys(actions))
            )
        }

    async def response_node(
        self,
        state: OnboardingState
    ) -> dict:

        try:
            response = await asyncio.wait_for(
                self.response_agent.execute(
                    state["decision"],
                    state.get("documentation")
                ),
                timeout=self.timeout
            )

            return {"response": response}

        except Exception as exc:

            fallback_messages = {
                OnboardingStatus.APPROVED:
                    "Su solicitud puede continuar. "
                    "Consulte los documentos requeridos.",

                OnboardingStatus.MANUAL_REVIEW:
                    "Su solicitud requiere una revisión adicional.",

                OnboardingStatus.REJECTED:
                    "Su solicitud no cumple las condiciones requeridas.",

                OnboardingStatus.ADDITIONAL_INFORMATION_REQUIRED:
                    "Necesitamos información adicional para continuar.",

                OnboardingStatus.TECHNICAL_ERROR:
                    "No fue posible completar su solicitud.",

                OnboardingStatus.PENDING:
                    "Su solicitud se encuentra en procesamiento."
            }

            return {
                "response": fallback_messages[
                    state["decision"].status
                ],
                "errors": [
                    self._build_error("response", exc)
                ]
            }