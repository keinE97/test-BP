from dataclasses import asdict
from langchain_core.tools import tool

from app.domain.ports.identity_port import IdentityPort
from app.domain.ports.risk_port import RiskPort
from app.domain.ports.documentation_port import DocumentationPort
from app.domain.entities.client import Client

from app.application.schemas.agent_schemas import (
    IdentityOutput,
    RiskOutput,
    DocumentationOutput
)


def create_identity_tool(
    adapter: IdentityPort,
    client: Client
):

    @tool
    async def verify_identity(document_id: str) -> dict:
        """Verifica la identidad del prospecto cliente."""

        if document_id != client.document_id:
            raise ValueError(
                "Identificación diferente a la solicitud original"
            )

        result = await adapter.verify_identity(document_id)

        validated = IdentityOutput.model_validate(
            asdict(result)
        )

        return validated.model_dump(mode="json")

    return verify_identity


def create_risk_tool(
    adapter: RiskPort,
    client: Client
):

    @tool
    async def check_risk_lists(
        name: str,
        document_id: str
    ) -> dict:
        """Consulta las listas de riesgo del prospecto."""

        if (
            document_id != client.document_id
            or name != client.name
        ):
            raise ValueError(
                "Datos diferentes a la solicitud original"
            )

        result = await adapter.check_risk_lists(
            name,
            document_id
        )

        validated = RiskOutput.model_validate({
            "risk_level": result.risk_level.value,
            "matches": result.matches
        })

        return validated.model_dump(mode="json")

    return check_risk_lists


def create_documentation_tool(
    adapter: DocumentationPort,
    client: Client
):

    @tool
    async def prepare_documentation(product: str) -> dict:
        """Consulta los documentos requeridos para el producto."""

        if product != client.product:
            raise ValueError(
                "Producto diferente a la solicitud original"
            )

        result = await adapter.prepare_documentation(
            product,
            client
        )

        validated = DocumentationOutput.model_validate(
            asdict(result)
        )

        return validated.model_dump(mode="json")

    return prepare_documentation