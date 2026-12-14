from functools import lru_cache

from app.infrastructure.config.settings import get_settings
from app.infrastructure.adapters.llm.llm_factory import LLMFactory

from app.infrastructure.adapters.tools.identity_mock import (
    IdentityMock
)
from app.infrastructure.adapters.tools.risk_mock import RiskMock
from app.infrastructure.adapters.tools.documentation_mock import (
    DocumentationMock
)

from app.application.agents.identity_agent import IdentityAgent
from app.application.agents.risk_agent import RiskAgent
from app.application.agents.documentation_agent import (
    DocumentationAgent
)
from app.application.agents.response_agent import ResponseAgent

from app.application.orchestration.onboarding_nodes import (
    OnboardingNodes
)
from app.application.orchestration.onboarding_graph import (
    OnboardingGraph
)
from app.application.orchestration.onboarding_use_case import (
    OnboardingUseCase
)

from app.domain.policies.onboarding_policies import OnboardingPolicy


@lru_cache
def get_onboarding_use_case() -> OnboardingUseCase:

    settings = get_settings()

    # LLM
    llm = LLMFactory.create(settings)

    # Adaptadores
    identity_adapter = IdentityMock()
    risk_adapter = RiskMock()
    documentation_adapter = DocumentationMock()

    # Agentes
    identity_agent = IdentityAgent(
        llm,
        identity_adapter
    )

    risk_agent = RiskAgent(
        llm,
        risk_adapter
    )

    documentation_agent = DocumentationAgent(
        llm,
        documentation_adapter
    )

    response_agent = ResponseAgent(llm)

    # Políticas
    policy = OnboardingPolicy()

    # Nodos
    nodes = OnboardingNodes(
        identity_agent=identity_agent,
        risk_agent=risk_agent,
        documentation_agent=documentation_agent,
        response_agent=response_agent,
        policy=policy,
        timeout=settings.llm_timeout
    )

    # Orquestador
    orchestrator = OnboardingGraph(nodes)

    # Caso de uso
    return OnboardingUseCase(orchestrator)