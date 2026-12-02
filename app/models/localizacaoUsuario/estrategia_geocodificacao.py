
import requests

from abc import ABC, abstractmethod
from dataclasses import dataclass


TIMEOUT = 10


# ==========================================
# Exceptions
# ==========================================

class CepNaoEncontrado(Exception):
    """A API não foi capaz de encontrar o CEP fornecido."""


class EnderecoNaoEncontrado(Exception):
    """A API não foi capaz de encontrar o endereço fornecido."""


# ==========================================
# Domain data
# ==========================================

@dataclass(frozen=True)
class DadosCep:
    latitude: float | None
    longitude: float | None
    codigo_municipio: int | None


# ==========================================
# API Adapters
# ==========================================

class BrasilApiCep:
    """Adapter responsável por consultar e interpretar a BrasilAPI."""

    BASE_URL = "https://brasilapi.com.br/api/cep/v2"

    def consultar(self, cep: str) -> DadosCep:
        response = requests.get(
            f"{self.BASE_URL}/{cep}",
            timeout=TIMEOUT
        )

        if response.status_code == 404:
            raise CepNaoEncontrado()

        response.raise_for_status()

        p = response.json()

        coordinates = (
            (p.get("location") or {}).get("coordinates") or {}
        )

        ibge = p.get("ibge") or {}

        codigo_municipio = ibge.get("city")

        return DadosCep(
            latitude=(
                float(coordinates["latitude"])
                if coordinates.get("latitude") is not None
                else None
            ),
            longitude=(
                float(coordinates["longitude"])
                if coordinates.get("longitude") is not None
                else None
            ),
            codigo_municipio=(
                int(codigo_municipio)
                if codigo_municipio is not None
                else None
            )
        )


class NominatimApi:
    """Adapter responsável por consultar e interpretar a API Nominatim."""

    BASE_URL = "https://nominatim.openstreetmap.org"
    HEADERS = {
        "User-Agent": "AjudaSP/1.0"
    }

    def buscar(self, texto: str) -> tuple[float, float]:
        params = {
            "q": texto,
            "format": "json",
            "limit": 1,
            "countrycodes": "br"
        }

        response = requests.get(
            f"{self.BASE_URL}/search",
            params=params,
            headers=self.HEADERS,
            timeout=TIMEOUT
        )

        response.raise_for_status()

        resultados = response.json()

        if not resultados:
            raise EnderecoNaoEncontrado()

        resultado = resultados[0]

        return (
            float(resultado["lat"]),
            float(resultado["lon"])
        )


# ==========================================
# Geocoding strategies
# ==========================================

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

    def __init__(self, dados: dict):
        super().__init__(dados)
        self.api = BrasilApiCep()

    def localizar(self) -> tuple[float, float]:
        cep = self.dados["cep"]

        dados_cep = self.api.consultar(cep)

        if dados_cep.latitude is None or dados_cep.longitude is None:
            raise CepNaoEncontrado(
                "O CEP foi encontrado, mas não possui coordenadas disponíveis."
            )

        return (
            dados_cep.latitude,
            dados_cep.longitude
        )


class GeocodificadorEndereco(EstrategiaGeocodificacao):

    def __init__(self, dados: dict):
        super().__init__(dados)
        self.api = NominatimApi()

    def localizar(self) -> tuple[float, float]:
        logradouro = self.dados["logradouro"]
        numero = self.dados["numero"]
        bairro = self.dados["bairro"]
        cidade = self.dados["cidade"]
        estado = self.dados["estado"]

        texto = ", ".join(
            str(p)
            for p in [logradouro, numero, bairro, cidade, estado]
            if p
        )

        return self.api.buscar(texto)


class GeocodificadorCidade(EstrategiaGeocodificacao):

    def __init__(self, dados: dict):
        super().__init__(dados)
        self.api = NominatimApi()

    def localizar(self) -> tuple[float, float]:
        cidade = self.dados["cidade"]
        estado = self.dados["estado"]

        texto = ", ".join(
            str(p)
            for p in [cidade, estado]
            if p
        )

        return self.api.buscar(texto)
