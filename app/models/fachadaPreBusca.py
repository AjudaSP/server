from app.models.estabelecimento import Estabelecimento
from app.models.formParser import ConfigBusca

class FachadaPreBusca:

    def __init__(
        self,
        config: ConfigBusca,
    ):
        self.config = config

    def filtrar(self) -> str:
        return ""