from dataclasses import dataclass, field
from domain.enums.risk_level import RiskLevel


@dataclass
class RiskResult:
    risk_level: RiskLevel
    matches: list[dict] = field(default_factory=list)