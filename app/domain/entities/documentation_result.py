from dataclasses import dataclass, field


@dataclass
class DocumentationResult:
    required_documents: list[str] = field(
        default_factory=list
    )