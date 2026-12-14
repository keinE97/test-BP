from uuid import uuid4

from app.domain.entities.client import Client
from app.domain.exceptions.onboarding_exceptions import (
    InvalidClientDataException
)

from app.application.orchestration.onboarding_graph import (
    OnboardingGraph
)
from app.application.orchestration.onboarding_state import (
    OnboardingState
)


class OnboardingUseCase:

    def __init__(self, orchestrator: OnboardingGraph):

        self.orchestrator = orchestrator

    async def execute(self, client: Client) -> dict:

        self._validate_client(client)

        initial_state: OnboardingState = {
            "request_id": str(uuid4()),
            "client": client,
            "identity": None,
            "risk": None,
            "documentation": None,
            "decision": None,
            "errors": [],
            "response": ""
        }

        return await self.orchestrator.execute(
            initial_state
        )

    def _validate_client(self, client: Client):

        if not client.document_id.strip():
            raise InvalidClientDataException(
                "La identificación es obligatoria"
            )

        if not client.name.strip():
            raise InvalidClientDataException(
                "El nombre es obligatorio"
            )

        if not client.product.strip():
            raise InvalidClientDataException(
                "El producto es obligatorio"
            )

        if not client.email.strip():
            raise InvalidClientDataException(
                "El correo electrónico es obligatorio"
            )