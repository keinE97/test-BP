from langgraph.graph import StateGraph, START, END

from app.application.orchestration.onboarding_state import (
    OnboardingState
)
from app.application.orchestration.onboarding_nodes import (
    OnboardingNodes
)
from app.application.orchestration.onboarding_routes import (
    route_after_evaluation,
    route_after_documentation
)


class OnboardingGraph:

    def __init__(self, nodes: OnboardingNodes):

        self.nodes = nodes
        self.graph = self._build_graph()

    def _build_graph(self):

        builder = StateGraph(OnboardingState)

        # Registrar nodos
        builder.add_node(
            "identity",
            self.nodes.identity_node
        )

        builder.add_node(
            "risk",
            self.nodes.risk_node
        )

        builder.add_node(
            "evaluation",
            self.nodes.evaluation_node
        )

        builder.add_node(
            "documentation",
            self.nodes.documentation_node
        )

        builder.add_node(
            "mitigation",
            self.nodes.mitigation_node
        )

        builder.add_node(
            "response",
            self.nodes.response_node
        )

        # Ejecución paralela
        builder.add_edge(START, "identity")
        builder.add_edge(START, "risk")

        # Esperar ambas verificaciones
        builder.add_edge(
            ["identity", "risk"],
            "evaluation"
        )

        # Evaluar elegibilidad
        builder.add_conditional_edges(
            "evaluation",
            route_after_evaluation,
            {
                "documentation": "documentation",
                "mitigation": "mitigation"
            }
        )

        # Evaluar resultado de documentación
        builder.add_conditional_edges(
            "documentation",
            route_after_documentation,
            {
                "response": "response",
                "mitigation": "mitigation"
            }
        )

        # Finalizar flujo
        builder.add_edge("mitigation", "response")
        builder.add_edge("response", END)

        return builder.compile()

    async def execute(
        self,
        state: OnboardingState
    ) -> dict:

        return await self.graph.ainvoke(
            state,
            config={
                "recursion_limit": 20
            }
        )