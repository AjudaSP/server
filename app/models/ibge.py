import requests
from typing import TypedDict, Any

class NenhumMunicipio(Exception):
    """A API não returnou nenhum municipio verifique o codigo de entrada."""

class Cidade(TypedDict):
    id: int
    nome:str 

class IBGEApi:
    base_url = "https://servicodados.ibge.gov.br/api/v1/localidades"

    @staticmethod
    def request_uf(uf: str):
        response = requests.get(f"{IBGEApi.base_url}/estados/{uf}/municipios")
        response.raise_for_status()
        if len(response.json())==0:
            raise NenhumMunicipio
        return IBGEApi.limpar(response.json(),['nome','id'])

    @staticmethod
    def limpar(dados,lista_de_informacoes):
        dados_limpos=[]
        for dado in dados:
            dados_limpos.append({i:dado[i] for i in lista_de_informacoes})
        return dados_limpos

    def request_regiao_imediada(regiao_imediata):
        response = requests.get(f"{IBGEApi.base_url}/regiao-imediata/{regiao_imediata}/municipios")
        response.raise_for_status()
        return response.json()
        