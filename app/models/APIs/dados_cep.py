from dataclasses import dataclass

@dataclass
class DadosCep:
    latitude: float | None
    longitude: float | None
    codigo_municipio: int | None