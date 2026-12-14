from langchain_core.language_models import BaseChatModel

from app.application.agents.base_agent import BaseAgent
from app.application.prompts.risk_prompt import RISK_PROMPT
from app.application.tools.agent_tools import create_risk_tool
from app.application.schemas.agent_schemas import RiskOutput

from app.domain.ports.risk_port import RiskPort
from app.domain.entities.client import Client
from app.domain.entities.risk_result import RiskResult
from app.domain.enums.risk_level import RiskLevel


class RiskAgent:

    def __init__(
        self,
        llm: BaseChatModel,
        adapter: RiskPort
    ):
        self.llm = llm
        self.adapter = adapter

    async def execute(self, client: Client) -> RiskResult:

        agent = BaseAgent(
            llm=self.llm,
            tool=create_risk_tool(self.adapter, client),
            prompt=RISK_PROMPT
        )

        result = await agent.execute({
            "name": client.name,
            "document_id": client.document_id
        })

        validated = RiskOutput.model_validate(result)

        return RiskResult(
            risk_level=RiskLevel(validated.risk_level),
            matches=validated.matches
        )