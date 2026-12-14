from app.domain.ports.documentation_port import DocumentationPort
from app.domain.entities.client import Client
from app.domain.entities.documentation_result import (
    DocumentationResult
)
from app.domain.exceptions.onboarding_exceptions import (
    DocumentationException,
    AmbiguousResultException
)


class DocumentationMock(DocumentationPort):

    async def prepare_documentation(
        self,
        product: str,
        client_data: Client
    ) -> DocumentationResult:

        if client_data.document_id == "1009":
            raise DocumentationException(
                "Servicio de documentación no disponible"
            )

        base_documents = [
            "Documento de identidad",
            "Comprobante de domicilio",
            "Formulario de vinculación"
        ]

        product_documents = {
            "cuenta_ahorros": [],
            "cuenta_corriente": [
                "Justificación de ingresos",
                "Declaración de origen de fondos"
            ],
            "tarjeta_credito": [
                "Justificación de ingresos",
                "Solicitud de tarjeta"
            ]
        }

        product = product.strip().lower()

        if product not in product_documents:
            raise AmbiguousResultException(
                f"No existen políticas para el producto: {product}"
            )

        response = {
            "required_documents": (
                base_documents + product_documents[product]
            )
        }

        return DocumentationResult(**response)