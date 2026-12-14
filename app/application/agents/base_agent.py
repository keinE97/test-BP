import json

from langchain.agents import create_agent
from langchain_core.language_models import BaseChatModel
from langchain_core.messages import ToolMessage
from langchain_core.tools import BaseTool

from app.domain.exceptions.onboarding_exceptions import (
    AmbiguousResultException
)


class BaseAgent:

    def __init__(
        self,
        llm: BaseChatModel,
        tool: BaseTool,
        prompt: str
    ):

        self.tool_name = tool.name

        self.agent = create_agent(
            model=llm,
            tools=[tool],
            system_prompt=prompt
        )

    async def execute(self, data: dict) -> dict:

        result = await self.agent.ainvoke(
            {
                "messages": [
                    {
                        "role": "user",
                        "content": json.dumps(
                            data,
                            ensure_ascii=False
                        )
                    }
                ]
            },
            config={
                "recursion_limit": 10
            }
        )

        tool_messages = [
            message
            for message in result["messages"]
            if isinstance(message, ToolMessage)
            and message.name == self.tool_name
        ]

        if len(tool_messages) != 1:
            raise AmbiguousResultException(
                "Se esperaba exactamente una ejecución "
                "de la herramienta autorizada"
            )

        tool_message = tool_messages[0]

        if tool_message.status == "error":
            raise AmbiguousResultException(
                "La herramienta no retornó un resultado válido"
            )

        try:
            content = tool_message.content

            if isinstance(content, str):
                content = json.loads(content)

            if not isinstance(content, dict):
                raise ValueError("Formato de respuesta inválido")

            return content

        except (ValueError, TypeError) as exc:
            raise AmbiguousResultException(
                "No fue posible interpretar el resultado"
            ) from exc