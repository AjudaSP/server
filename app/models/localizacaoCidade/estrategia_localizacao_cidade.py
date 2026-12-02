
from abc import abstractmethod, ABC
import unicodedata

from app.models.APIs.ibge import IBGEApi
from app.models.APIs.brasil_api_cep import BrasilApiCep
from app.models.APIs.geolocation_service import (
    GeolocationService,
    get_geolocation_service,
)
from app.exceptions import ImpossivelLocalizarCidade, CepNaoEncontrado


def normalize(text: str) -> str:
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
        geolocation_service: GeolocationService = get_geolocation_service()

        dados = geolocation_service.localizar_cidade_por_lat_lon(
            self.dados.get("latitude"),
            self.dados.get("longitude")
        )

        if dados:
            return LocalizadorCidade(dados).localizar()

        raise ImpossivelLocalizarCidade(
            "Impossível localizar a cidade a partir das coordenadas fornecidas."
        )


class LocalizadorCep(EstrategiaLocalizacao):

    def localizar(self) -> int:
        dados = BrasilApiCep().consultar(self.dados["cep"])

        if dados.codigo_municipio is None:
            raise CepNaoEncontrado("CEP sem código de município.")

        return dados.codigo_municipio


class LocalizadorCidade(EstrategiaLocalizacao):

    def localizar(self) -> int:
        cidade = self.dados.get("cidade")
        estado = self.dados.get("estado")

        municipios = IBGEApi.request_uf(estado)

        for cidade_dict in municipios:
            cidade_ibge = cidade_dict["nome"]
            codigo = cidade_dict["id"]

            if normalize(cidade_ibge) == normalize(cidade):
                return codigo

        raise ImpossivelLocalizarCidade("Impossível localizar")
