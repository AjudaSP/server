from abc import ABC, abstractmethod

from app.models.APIs.brasil_api_cep import BrasilApiCep
from app.models.APIs.nominatim_api import NominatimApi
from app.exceptions import CepNaoEncontrado


class EstrategiaGeocodificacao(ABC):

    def __init__(self, dados: dict):
        self.dados = dados

    @abstractmethod
    def localizar(self) -> tuple[float, float]:
        pass


class GeocodificadorLatLon(EstrategiaGeocodificacao):

    def localizar(self):
        return (
            self.dados["latitude"],
            self.dados["longitude"]
        )


class GeocodificadorCep(EstrategiaGeocodificacao):

    def localizar(self) -> tuple[float, float]:
        dados_cep = BrasilApiCep().consultar(self.dados["cep"])

        if dados_cep.latitude is None or dados_cep.longitude is None:
            raise CepNaoEncontrado(
                "O CEP foi encontrado, mas não possui coordenadas disponíveis."
            )

        return (
            dados_cep.latitude,
            dados_cep.longitude
        )


class GeocodificadorEndereco(EstrategiaGeocodificacao):

    def localizar(self) -> tuple[float, float]:
        campos = [
            self.dados["logradouro"],
            self.dados["numero"],
            self.dados["bairro"],
            self.dados["cidade"],
            self.dados["estado"]
        ]

        texto = ", ".join(str(p) for p in campos if p)

        return NominatimApi().buscar(texto)


class GeocodificadorCidade(EstrategiaGeocodificacao):

    def localizar(self) -> tuple[float, float]:
        campos = [
            self.dados["cidade"],
            self.dados["estado"]
        ]

        texto = ", ".join(str(p) for p in campos if p)

        return NominatimApi().buscar(texto)