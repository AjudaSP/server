from app.models.formParser import ConfigBusca
from app.models.estabelecimento import Estabelecimento
from app.models.cnes import PaginadorCnesApi


class Pesquisador:
    def __init__(self, config: ConfigBusca, query: dict):
        self.config = config
        self.query = query

    def pesquisar(self) -> list[Estabelecimento]:

        dados = PaginadorCnesApi.request(**self.query)

        campos_estabelecimento = Estabelecimento.__annotations__.keys()

        estabelecimentos: list[Estabelecimento] = [
            Estabelecimento(**{
                chave: valor
                for chave, valor in dados_estabelecimento.items()
                if chave in campos_estabelecimento
            })
            for dados_estabelecimento in dados['estabelecimentos']
        ]

        return estabelecimentos
