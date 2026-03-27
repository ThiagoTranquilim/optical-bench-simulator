from dataclasses import dataclass, field


@dataclass
class DUT:
    serial: str
    lote: str
    canal: int
    target_temperature: float
    measurements: list = field(default_factory=list)
    final_status: str = "PENDING"
