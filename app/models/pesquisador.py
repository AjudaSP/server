from app.models.formParser import ConfigBusca
from app.models.estabelecimento import Estabelecimento
from app.models.cnes import PaginadorCnesApi


class Pesquisador:
    def __init__(self, config: ConfigBusca, query: dict):
        self.config = config
        self.query = query

    def pesquisar(self) -> list[Estabelecimento]:

        dados = PaginadorCnesApi.request(**self.query)

        campos = set(Estabelecimento.__annotations__)

        resultado = []

        for estabelecimento in dados["estabelecimentos"]:

            filtrado = {
                chave: valor
                for chave, valor in estabelecimento.items()
                if chave in campos
            }

            resultado.append(filtrado)

        return resultado