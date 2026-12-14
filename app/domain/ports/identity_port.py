from abc import ABC, abstractmethod
from domain.entities.identity_result import IdentityResult


class IdentityPort(ABC):

    @abstractmethod
    async def verify_identity(
        self,
        document_id: str
    ) -> IdentityResult:
        pass