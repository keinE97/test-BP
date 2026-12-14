from langchain_core.language_models import BaseChatModel
from langchain_google_genai import ChatGoogleGenerativeAI

from app.infrastructure.config.settings import Settings
from app.domain.exceptions.onboarding_exceptions import (
    LLMConfigurationException
)


class GeminiAdapter:

    @staticmethod
    def create(settings: Settings) -> BaseChatModel:

        if (
            not settings.google_api_key
            or not settings.google_api_key.get_secret_value()
        ):
            raise LLMConfigurationException(
                "GOOGLE_API_KEY no está configurada"
            )

        try:
            return ChatGoogleGenerativeAI(
                model=settings.gemini_model,
                google_api_key=(
                    settings.google_api_key.get_secret_value()
                ),
                temperature=settings.llm_temperature,
                timeout=settings.llm_timeout,
                max_retries=0
            )

        except Exception as exc:
            raise LLMConfigurationException(
                "No fue posible inicializar Gemini"
            ) from exc