from dataclasses import dataclass


@dataclass
class Client:
    document_id: str
    name: str
    email: str
    product: str