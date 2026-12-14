from app.domain.ports.identity_port import IdentityPort
from app.domain.entities.identity_result import IdentityResult
from app.domain.exceptions.onboarding_exceptions import (
    IdentityVerificationException,
    AmbiguousResultException
)


class IdentityMock(IdentityPort):

    async def verify_identity(
        self,
        document_id: str
    ) -> IdentityResult:

        responses = {
            "1001": {"verified": True, "confidence": 0.98},
            "1002": {"verified": True, "confidence": 0.65},
            "1003": {"verified": False, "confidence": 0.95},
            "1004": {"verified": True, "confidence": 0.97},
            "1005": {"verified": True, "confidence": 0.96},
            "1007": {"verified": True, "confidence": 0.98},
            "1009": {"verified": True, "confidence": 0.80}
        }

        if document_id == "1006":
            raise IdentityVerificationException(
                "Servicio de identidad no disponible"
            )

        if document_id == "1008":
            raise AmbiguousResultException(
                "El resultado de identidad es inconsistente"
            )

        response = responses.get(document_id)

        if response is None:
            raise AmbiguousResultException(
                "No existe información suficiente de identidad"
            )

        return IdentityResult(**response)