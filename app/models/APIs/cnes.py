import requests
from typing import TypedDict, Any
from app.models.estabelecimento.estabelecimento import Estabelecimento


class CnesApi:
    base_url = "https://apidadosabertos.saude.gov.br/cnes"
   
    @staticmethod
    def request(
            tipo_de_unidade: int,
            codigo_municipio: int,
            filtros: dict | None = None,
            limit: int = 20,
            offset: int = 0
            ):
        response = requests.get(
            f"{CnesApi.base_url}/estabelecimentos",
            params={
                "codigo_tipo_unidade": tipo_de_unidade,
                "codigo_municipio": codigo_municipio,
                "limit": limit,
                "offset": offset,
                **filtros,
            },
        )

        response.raise_for_status()
        return response

class PaginadorCnesApi:
    @staticmethod
    def request(
            tipo_de_unidade: int,
            codigo_municipio: int,
            filtros: dict = {}
            ):
        offset = 0
        estabelecimentos = []
        while True:
            # print(f"Página {int(offset/20 + 1)}")
            response = CnesApi.request(tipo_de_unidade, int(str(codigo_municipio)[:6]), filtros, limit=20, offset=offset)

            PaginadorCnesApi.json_concat(estabelecimentos, response)

            # Para quando estamos na ou passamos da ultima pagina
            if (len(response.json()['estabelecimentos'])) < 20:
                break

            offset += 20

        return {'estabelecimentos': estabelecimentos}

    @staticmethod
    def json_concat(estabelecimentos: list[dict], response: requests.Response):
        json_response = response.json()
        novos_estabelecimentos = json_response['estabelecimentos']
        estabelecimentos.extend(novos_estabelecimentos)


    
