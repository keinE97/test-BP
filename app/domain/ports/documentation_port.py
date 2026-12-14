from abc import ABC, abstractmethod
from domain.entities.client import Client
from domain.entities.documentation_result import (
    DocumentationResult
)


class DocumentationPort(ABC):

    @abstractmethod
    async def prepare_documentation(
        self,
        product: str,
        client_data: Client
    ) -> DocumentationResult:
        pass