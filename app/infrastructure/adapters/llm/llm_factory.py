from langchain_core.language_models import BaseChatModel

from app.infrastructure.config.settings import Settings
from app.infrastructure.adapters.llm.gemini_adapter import (
    GeminiAdapter
)
from app.infrastructure.adapters.llm.bedrock_adapter import (
    BedrockAdapter
)
from app.domain.exceptions.onboarding_exceptions import (
    LLMConfigurationException
)


class LLMFactory:

    _providers = {
        "gemini": GeminiAdapter,
        "bedrock": BedrockAdapter
    }

    @classmethod
    def create(cls, settings: Settings) -> BaseChatModel:

        provider = cls._providers.get(
            settings.llm_provider
        )

        if provider is None:
            raise LLMConfigurationException(
                "Proveedor LLM no soportado"
            )

        return provider.create(settings)