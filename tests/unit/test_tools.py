import pytest

from app.infrastructure.adapters.tools.identity_mock import (
    IdentityMock
)
from app.infrastructure.adapters.tools.risk_mock import (
    RiskMock
)
from app.infrastructure.adapters.tools.documentation_mock import (
    DocumentationMock
)
from app.domain.entities.client import Client
from app.domain.enums.risk_level import RiskLevel
from app.domain.exceptions.onboarding_exceptions import (
    IdentityVerificationException,
    RiskVerificationException,
    DocumentationException,
    AmbiguousResultException
)


@pytest.mark.asyncio
async def test_identity_success():
    tool = IdentityMock()

    result = await tool.verify_identity("1001")

    assert result.verified is True
    assert result.confidence == 0.98


@pytest.mark.asyncio
async def test_identity_low_confidence():
    tool = IdentityMock()

    result = await tool.verify_identity("1002")

    assert result.confidence < 0.8


@pytest.mark.asyncio
async def test_identity_error():
    tool = IdentityMock()

    with pytest.raises(IdentityVerificationException):
        await tool.verify_identity("1006")


@pytest.mark.asyncio
async def test_identity_ambiguous():
    tool = IdentityMock()

    with pytest.raises(AmbiguousResultException):
        await tool.verify_identity("1008")


@pytest.mark.asyncio
async def test_risk_low():
    tool = RiskMock()

    result = await tool.check_risk_lists(
        "Cliente de prueba", "1001"
    )

    assert result.risk_level == RiskLevel.LOW
    assert result.matches == []


@pytest.mark.asyncio
async def test_risk_high():
    tool = RiskMock()

    result = await tool.check_risk_lists(
        "Cliente de prueba", "1004"
    )

    assert result.risk_level == RiskLevel.HIGH
    assert len(result.matches) > 0


@pytest.mark.asyncio
async def test_risk_error():
    tool = RiskMock()

    with pytest.raises(RiskVerificationException):
        await tool.check_risk_lists(
            "Cliente de prueba", "1007"
        )


@pytest.mark.asyncio
async def test_documentation_success():
    tool = DocumentationMock()

    client = Client(
        document_id="1001",
        name="Cliente de prueba",
        email="test@example.com",
        product="cuenta_ahorros"
    )

    result = await tool.prepare_documentation(
        client.product, client
    )

    assert len(result.required_documents) == 3


@pytest.mark.asyncio
async def test_documentation_error():
    tool = DocumentationMock()

    client = Client(
        document_id="1009",
        name="Cliente de prueba",
        email="test@example.com",
        product="cuenta_ahorros"
    )

    with pytest.raises(DocumentationException):
        await tool.prepare_documentation(
            client.product, client
        )


@pytest.mark.asyncio
async def test_documentation_unknown_product():
    tool = DocumentationMock()

    client = Client(
        document_id="1001",
        name="Cliente de prueba",
        email="test@example.com",
        product="desconocido"
    )

    with pytest.raises(AmbiguousResultException):
        await tool.prepare_documentation(
            client.product, client
        )