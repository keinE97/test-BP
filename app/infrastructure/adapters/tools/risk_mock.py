from app.domain.ports.risk_port import RiskPort
from app.domain.entities.risk_result import RiskResult
from app.domain.enums.risk_level import RiskLevel
from app.domain.exceptions.onboarding_exceptions import (
    RiskVerificationException,
    AmbiguousResultException
)


class RiskMock(RiskPort):

    async def check_risk_lists(
        self,
        name: str,
        document_id: str
    ) -> RiskResult:

        if document_id == "1007":
            raise RiskVerificationException(
                "Servicio de listas de riesgo no disponible"
            )

        if document_id == "1004":
            response = {
                "risk_level": "high",
                "matches": [
                    {
                        "list": "RESTRICTIVE_LIST_MOCK",
                        "name": name,
                        "document_id": document_id
                    }
                ]
            }

        elif document_id == "1005":
            response = {
                "risk_level": "medium",
                "matches": [
                    {
                        "list": "WATCH_LIST_MOCK",
                        "name": name,
                        "document_id": document_id
                    }
                ]
            }

        elif document_id in {
            "1001", "1002", "1003",
            "1006", "1008", "1009"
        }:
            response = {
                "risk_level": "low",
                "matches": []
            }

        else:
            raise AmbiguousResultException(
                "No existe información suficiente de riesgo"
            )

        return RiskResult(
            risk_level=RiskLevel(response["risk_level"]),
            matches=response["matches"]
        )