from langchain_core.language_models import BaseChatModel

from app.application.agents.base_agent import BaseAgent
from app.application.prompts.documentation_prompt import (
    DOCUMENTATION_PROMPT
)
from app.application.tools.agent_tools import (
    create_documentation_tool
)
from app.application.schemas.agent_schemas import (
    DocumentationOutput
)

from app.domain.ports.documentation_port import DocumentationPort
from app.domain.entities.client import Client
from app.domain.entities.documentation_result import (
    DocumentationResult
)


class DocumentationAgent:

    def __init__(
        self,
        llm: BaseChatModel,
        adapter: DocumentationPort
    ):
        self.llm = llm
        self.adapter = adapter

    async def execute(
        self,
        client: Client
    ) -> DocumentationResult:

        agent = BaseAgent(
            llm=self.llm,
            tool=create_documentation_tool(self.adapter, client),
            prompt=DOCUMENTATION_PROMPT
        )

        result = await agent.execute({
            "product": client.product
        })

        validated = DocumentationOutput.model_validate(result)

        return DocumentationResult(
            required_documents=validated.required_documents
        )