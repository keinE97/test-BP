from langchain_core.language_models import BaseChatModel

from app.application.agents.base_agent import BaseAgent
from app.application.prompts.identity_prompt import IDENTITY_PROMPT
from app.application.tools.agent_tools import create_identity_tool
from app.application.schemas.agent_schemas import IdentityOutput

from app.domain.ports.identity_port import IdentityPort
from app.domain.entities.client import Client
from app.domain.entities.identity_result import IdentityResult


class IdentityAgent:

    def __init__(
        self,
        llm: BaseChatModel,
        adapter: IdentityPort
    ):
        self.llm = llm
        self.adapter = adapter

    async def execute(self, client: Client) -> IdentityResult:

        agent = BaseAgent(
            llm=self.llm,
            tool=create_identity_tool(self.adapter, client),
            prompt=IDENTITY_PROMPT
        )

        result = await agent.execute({
            "document_id": client.document_id
        })

        validated = IdentityOutput.model_validate(result)

        return IdentityResult(
            verified=validated.verified,
            confidence=validated.confidence
        )