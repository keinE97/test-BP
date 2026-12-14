from dataclasses import dataclass


@dataclass
class IdentityResult:
    verified: bool
    confidence: float

    def __post_init__(self):
        if not 0 <= self.confidence <= 1:
            raise ValueError(
                "La confianza debe estar entre 0 y 1"
            )