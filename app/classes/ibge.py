import requests
from typing import TypedDict, Any


class Cidade(TypedDict):
    id: int
    nome:str 
    microrregiao: dict
    regiao_imediata: dict

class IBGEApi:
    base_url = "https://servicodados.ibge.gov.br/api/v1/localidades"

    @staticmethod
    def request_uf(uf: str):
        response = requests.get(f"{IBGEApi.base_url}/estados/{uf}/municipios")
        response.raise_for_status()
        return response.json()

    def request_regiao_imediada(regiao_imediata):
        response = requests.get(f"{IBGEApi.base_url}/regiao-imediata/{regiao_imediata}/municipios")
        response.raise_for_status()
        return response.json()
        