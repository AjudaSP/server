import requests
from abc import abstractmethod, ABC

from requests.models import HTTPError

from app.models.formParser import ConfigBusca

from app.models.ibge import IBGEApi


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

    def __init__(self, config: ConfigBusca):
        self.config = config

    @abstractmethod
    def localizar(self) -> int:
        pass

class LocalizadorLatLon(EstrategiaLocalizacao):

    def __init__(self, config: ConfigBusca):
        self.config = config

    @abstractmethod
    def localizar(self) -> int:
        return ImpossivelLocalizarCidade("Impossível localizar")

class LocalizadorCep(EstrategiaLocalizacao):
    base_url = "https://brasilapi.com.br/api/cep/v2"

    def _request(self, cep: str) -> requests.Response:
        response = requests.get(f"{LocalizadorCep.base_url}/{cep}", timeout=TIMEOUT)
        if response.status_code == 404:
            raise CepNaoEncontrado
        response.raise_for_status()
        return response

    def localizar(self):
        cep = self.config.campos_localizacao["cep"]

        response = self._request(cep)
        codigoCidade = AdapterBrasilAPI.parse(response)
        return codigoCidade


class LocalizadorCidade(EstrategiaLocalizacao):

    def localizar(self):
        cidade = self.config.campos_localizacao["cidade"]
        estado = self.config.campos_localizacao["estado"]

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

