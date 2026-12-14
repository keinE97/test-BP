from abc import ABC, abstractmethod
from domain.entities.risk_result import RiskResult


class RiskPort(ABC):

    @abstractmethod
    async def check_risk_lists(
        self,
        name: str,
        document_id: str
    ) -> RiskResult:
        pass