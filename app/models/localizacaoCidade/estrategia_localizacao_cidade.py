import requests
from abc import abstractmethod, ABC

from requests.models import HTTPError

from app.models.APIs.ibge import IBGEApi

from app.models.APIs.geolocation_service import GeolocationService, get_geolocation_service


TIMEOUT = 10


class CepNaoEncontrado(Exception):
    """A API não foi capaz de encontrar o CEP fornecido."""


class EnderecoNaoEncontrado(Exception):
    """A API não foi capaz de encontrar o endereço fornecido."""

class ImpossivelLocalizarCidade(Exception):
    """Não foi possível localizar a cidade do usuário"""

import unicodedata

def normalize(text):
    return ''.join(
        c for c in unicodedata.normalize('NFD', text)
        if unicodedata.category(c) != 'Mn'
    ).casefold()


class EstrategiaLocalizacao(ABC):

    def __init__(self, dados: dict):
        self.dados = dados

    @abstractmethod
    def localizar(self) -> int:
        pass

class LocalizadorLatLon(EstrategiaLocalizacao):

    def localizar(self) -> int:
        geolocationService : GeolocationService = get_geolocation_service()
        dados = geolocationService.localizar_cidade_por_lat_lon(self.dados.get("latitude"), self.dados.get("longitude"))
        if dados:
            return LocalizadorCidade(dados).localizar()
        else:
            raise ImpossivelLocalizarCidade("Impossível localizar a cidade a partir das coordenadas fornecidas.")

class LocalizadorCep(EstrategiaLocalizacao):
    base_url = "https://brasilapi.com.br/api/cep/v2"

    def _request(self, cep: str) -> requests.Response:
        response = requests.get(f"{LocalizadorCep.base_url}/{cep}", timeout=TIMEOUT)
        if response.status_code == 404:
            raise CepNaoEncontrado
        response.raise_for_status()
        return response

    def localizar(self):
        cep = self.dados.get("cep")

        response = self._request(cep)
        codigoCidade = AdapterBrasilAPI.parse(response)
        return codigoCidade


class LocalizadorCidade(EstrategiaLocalizacao):

    def localizar(self):
        cidade = self.dados.get("cidade")
        estado = self.dados.get("estado")

        response = IBGEApi.request_uf(estado)

        for cidade_dict in response:
            cidade_ibge = cidade_dict['nome']
            codigo = cidade_dict['id']
            if normalize(cidade_ibge) == normalize(cidade):
                return codigo
            
        raise ImpossivelLocalizarCidade("Impossível localizar")


class AdapterBrasilAPI:
    
    @staticmethod
    def parse(response: requests.Response) -> int:
        try:
            response_json = response.json()
            codigoCidade = int(response_json['ibge']['city'])
        except KeyError:
            raise CepNaoEncontrado
        return codigoCidade

