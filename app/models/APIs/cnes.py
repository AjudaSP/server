import requests
import os
from functools import lru_cache
from app.models.estabelecimento.estabelecimento import Estabelecimento

PROXY = os.getenv("CNES_PROXY")
PROXIES = {"https": PROXY} if PROXY else None

TIMEOUT = 10
BASE_URL = "https://apidadosabertos.saude.gov.br/cnes"


class CnesApi:
    base_url = BASE_URL
    BASE_URL = BASE_URL

    @staticmethod
    def request(
        tipo_de_unidade: int,
        codigo_municipio: int,
        filtros: dict | None = None,
        limit: int = 20,
        offset: int = 0
    ):

        filtros = filtros or {}

        response = requests.get(
            f"{BASE_URL}/estabelecimentos",
            params={
                "codigo_tipo_unidade": tipo_de_unidade,
                "codigo_municipio": codigo_municipio,
                "limit": limit,
                "offset": offset,
                **filtros,
            },
            timeout=TIMEOUT,
            proxies=PROXIES
        )

        response.raise_for_status()

        return response


class PaginadorCnesApi:

    @staticmethod
    @lru_cache(maxsize=100)
    def _buscar_por_municipio(
        tipo_de_unidade: int,
        codigo_municipio: int,
        filtros_json: str
    ) -> tuple[dict, ...]:

        import json

        filtros = json.loads(filtros_json)

        offset = 0
        estabelecimentos = []

        while True:

            response = CnesApi.request(
                tipo_de_unidade,
                codigo_municipio,
                filtros,
                limit=20,
                offset=offset
            )

            dados = response.json()
            novos_estabelecimentos = dados["estabelecimentos"]

            estabelecimentos.extend(novos_estabelecimentos)

            if len(novos_estabelecimentos) < 20:
                break

            offset += 20

        return tuple(estabelecimentos)

    @staticmethod
    def request(
        tipo_de_unidade: int,
        codigo_municipio: int,
        filtros: dict | None = None
    ):

        import json

        filtros = filtros or {}

        filtros_json = json.dumps(
            filtros,
            sort_keys=True,
            ensure_ascii=False
        )

        estabelecimentos = PaginadorCnesApi._buscar_por_municipio(
            tipo_de_unidade,
            int(str(codigo_municipio)[:6]),
            filtros_json
        )

        return {
            "estabelecimentos": list(estabelecimentos)
        }
