import requests
from abc import abstractmethod, ABC

from requests.models import HTTPError

from app.models.formParser import ConfigBusca


TIMEOUT = 10


class CepNaoEncontrado(Exception):
    """A API não foi capaz de encontrar o CEP fornecido."""


class EnderecoNaoEncontrado(Exception):
    """A API não foi capaz de encontrar o endereço fornecido."""


class EstrategiaLocalizacao(ABC):

    def __init__(self, config: ConfigBusca):
        self.config = config

    @abstractmethod
    def localizar(self) -> list[float, float]:
        pass

class LocalizadorLatLon(EstrategiaLocalizacao):

    def __init__(self, config: ConfigBusca):
        self.config = config

    @abstractmethod
    def localizar(self) -> list[float, float]:
        return (self.config.campos_localizacao_usuario["latitude"], self.config.campos_localizacao_usuario["longitude"])


class LocalizadorCep(EstrategiaLocalizacao):
    base_url = "https://brasilapi.com.br/api/cep/v2"

    def _request(self, cep: str) -> requests.Response:
        response = requests.get(f"{LocalizadorCep.base_url}/{cep}", timeout=TIMEOUT)
        if response.status_code == 404:
            raise CepNaoEncontrado
        response.raise_for_status()
        return response

    def localizar(self):
        cep = self.config.campos_localizacao_usuario["cep"]

        response = self._request(cep)
        coords = AdapterBrasilAPI.parse(response)
        return coords


class LocalizadorEndereco(EstrategiaLocalizacao):
    base_url = "https://nominatim.openstreetmap.org"
    search_headers = {
            "User-Agent": "AjudaSP/1.0"
            }

    def _request(self, search: str) -> requests.Response:
        search_params = {
                "q": search,
                "format": "json",
                "limit": 1,
                "countrycodes": "br"
                }
        response = requests.get(
                f"{LocalizadorEndereco.base_url}/search",
                params=search_params,
                headers=LocalizadorEndereco.search_headers,
                timeout=TIMEOUT
                )
        response.raise_for_status()
        return response

    def localizar(self):
        logradouro = self.config.campos_localizacao_usuario["logradouro"]
        numero = self.config.campos_localizacao_usuario["numero"]
        bairro = self.config.campos_localizacao_usuario["bairro"]
        cidade = self.config.campos_localizacao_usuario["cidade"]
        estado = self.config.campos_localizacao_usuario["estado"]
        search = ", ".join(str(p) for p in [logradouro, numero, bairro, cidade, estado] if p)

        response = self._request(search)
        coords = AdapterNominatimAPI.parse(response)
        return coords


class AdapterBrasilAPI:
    
    @staticmethod
    def parse(response: requests.Response) -> list[float, float]:
        try:
            response_json = response.json()
            latitude = float(response_json['location']['coordinates']['latitude'])
            longitude = float(response_json['location']['coordinates']['longitude'])
        except KeyError:
            raise CepNaoEncontrado
        return (latitude, longitude)


class AdapterNominatimAPI:
    
    @staticmethod
    def parse(response: requests.Response) -> list[float, float]:
        try:
            response_json = response.json()
            latitude = float(response_json[0]['lat'])
            longitude = float(response_json[0]['lon'])
        except IndexError:
            raise EnderecoNaoEncontrado
        return (latitude, longitude)

