from app.models.estabelecimento.estabelecimento import Estabelecimento
from app.models.APIs.cnes import PaginadorCnesApi


class Pesquisador:
    def __init__(self, query: dict):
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