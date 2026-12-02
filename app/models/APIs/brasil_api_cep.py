import requests

from app.models.APIs.dados_cep import DadosCep
from app.exceptions import CepNaoEncontrado


class BrasilApiCep:

    BASE_URL = "https://brasilapi.com.br/api/cep/v2"
    TIMEOUT = 10

    def consultar(self, cep: str) -> DadosCep:
        response = requests.get(
            f"{self.BASE_URL}/{cep}",
            timeout=self.TIMEOUT
        )

        if response.status_code == 404:
            raise CepNaoEncontrado()

        response.raise_for_status()

        dados = response.json()

        coordenadas = (
            dados.get("location", {}).get("coordinates") or {}
        )
        ibge = dados.get("ibge") or {}

        codigo = ibge.get("city")

        return DadosCep(
            latitude=float(coordenadas["latitude"])
                if coordenadas.get("latitude") else None,
            longitude=float(coordenadas["longitude"])
                if coordenadas.get("longitude") else None,
            codigo_municipio=int(codigo) if codigo else None
        )