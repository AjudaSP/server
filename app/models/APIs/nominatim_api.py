import requests
from app.exceptions import EnderecoNaoEncontrado

class NominatimApi:

    BASE_URL = "https://nominatim.openstreetmap.org/search"
    TIMEOUT = 10

    @staticmethod
    def buscar(texto: str) -> tuple[float, float]:
        response = requests.get(
            NominatimApi.BASE_URL,
            params={
                "q": texto,
                "format": "json",
                "limit": 1,
                "countrycodes": "br"
            },
            headers={
                "User-Agent": "AjudaSP/1.0"
            },
            timeout=NominatimApi.TIMEOUT
        )

        response.raise_for_status()

        resultados = response.json()

        if not resultados:
            raise EnderecoNaoEncontrado()

        return (
            float(resultados[0]["lat"]),
            float(resultados[0]["lon"])
        )