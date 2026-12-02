import requests

from functools import lru_cache
from typing import TypedDict

from app.exceptions import NenhumMunicipio

TIMEOUT = 10

class Cidade(TypedDict):
    id: int
    nome: str

class IBGEApi:

    BASE_URL = "https://servicodados.ibge.gov.br/api/v1/localidades"

    @staticmethod
    @lru_cache(maxsize=27)
    def request_uf(uf: str) -> list[dict]:

        uf = uf.upper()

        response = requests.get(
            f"{IBGEApi.BASE_URL}/estados/{uf}/municipios",
            timeout=TIMEOUT
        )

        response.raise_for_status()

        dados = response.json()

        if not dados:
            raise NenhumMunicipio()

        municipios = IBGEApi.limpar(
            dados,
            ["nome", "id"]
        )

        return [
            {"nome": municipio["nome"], "id": municipio["id"]}
            for municipio in municipios
        ]

    @staticmethod
    def limpar(
        dados: list[dict],
        lista_de_informacoes: list[str]
    ) -> list[dict]:

        return [
            {
                chave: dado[chave]
                for chave in lista_de_informacoes
            }
            for dado in dados
        ]

    @staticmethod
    def request_regiao_imediata(
        regiao_imediata: int
    ) -> list[dict]:

        response = requests.get(
            f"{IBGEApi.BASE_URL}/regiao-imediata/{regiao_imediata}/municipios",
            timeout=TIMEOUT
        )

        response.raise_for_status()

        return response.json()
