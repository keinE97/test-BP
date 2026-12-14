import json

from langchain_core.language_models import BaseChatModel
from langchain_core.messages import SystemMessage, HumanMessage

from app.application.prompts.response_prompt import RESPONSE_PROMPT

from app.domain.entities.onboarding_decision import (
    OnboardingDecision
)
from app.domain.entities.documentation_result import (
    DocumentationResult
)
from app.domain.enums.onboarding_status import OnboardingStatus
from app.domain.exceptions.onboarding_exceptions import (
    AmbiguousResultException
)


class ResponseAgent:

    def __init__(self, llm: BaseChatModel):
        self.llm = llm

    async def execute(
        self,
        decision: OnboardingDecision,
        documentation: DocumentationResult | None = None
    ) -> str:

        public_messages = {
            OnboardingStatus.APPROVED:
                "El cliente es apto para continuar el proceso.",

            OnboardingStatus.MANUAL_REVIEW:
                "La solicitud requiere validaciones adicionales.",

            OnboardingStatus.REJECTED:
                "La solicitud no cumple las condiciones requeridas.",

            OnboardingStatus.ADDITIONAL_INFORMATION_REQUIRED:
                "Se requiere información adicional.",

            OnboardingStatus.TECHNICAL_ERROR:
                "No fue posible completar la solicitud.",

            OnboardingStatus.PENDING:
                "La solicitud se encuentra en procesamiento."
        }

        public_actions = {
            OnboardingStatus.APPROVED:
                "Presentar los documentos requeridos.",

            OnboardingStatus.MANUAL_REVIEW:
                "Esperar la revisión de un especialista.",

            OnboardingStatus.REJECTED:
                "Contactar al banco para obtener orientación.",

            OnboardingStatus.ADDITIONAL_INFORMATION_REQUIRED:
                "Contactar al banco para completar la información.",

            OnboardingStatus.TECHNICAL_ERROR:
                "Intentar nuevamente o contactar al banco.",

            OnboardingStatus.PENDING:
                "Esperar la finalización del proceso."
        }

        data = {
            "status": decision.status.value,
            "message": public_messages[decision.status],
            "next_action": public_actions[decision.status],
            "required_documents": (
                documentation.required_documents
                if documentation
                and decision.status == OnboardingStatus.APPROVED
                else []
            )
        }

        response = await self.llm.ainvoke([
            SystemMessage(content=RESPONSE_PROMPT),
            HumanMessage(
                content=json.dumps(
                    data,
                    ensure_ascii=False
                )
            )
        ])

        if not isinstance(response.content, str):
            raise AmbiguousResultException(
                "Formato de respuesta del cliente inválido"
            )

        if not response.content.strip():
            raise AmbiguousResultException(
                "El agente generó una respuesta vacía"
            )

        return response.content