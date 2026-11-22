import requests
from typing import TypedDict, Any


# hehe
class Estabelecimento(TypedDict):
    nome_fantasia: str
    codigo_cep_estabelecimento: str
    endereco_estabelecimento: str
    numero_estabelecimento: str
    bairro_estabelecimento: str
    numero_telefone_estabelecimento: str
    latitude_estabelecimento_decimo_grau: float
    longitude_estabelecimento_decimo_grau: float
    descricao_turno_atendimento: str
    estabelecimento_faz_atendimento_ambulatorial_sus: str
    estabelecimento_possui_centro_cirurgico: int
    estabelecimento_possui_centro_obstetrico: int
    estabelecimento_possui_centro_neonatal: int
    estabelecimento_possui_atendimento_hospitalar: int
    estabelecimento_possui_servico_apoio: int
    estabelecimento_possui_atendimento_ambulatorial: int


class CnesApi:
    base_url = "https://apidadosabertos.saude.gov.br/cnes"
   
    @staticmethod
    def request(tipo_de_unidade: int, codigo_municipio: int, limit: int = 20, offset: int = 0):
        response = requests.get(
            f"{CnesApi.base_url}/estabelecimentos",
            params={
                "codigo_tipo_unidade": tipo_de_unidade,
                "codigo_municipio": codigo_municipio,
                "limit": limit,
                "offset": offset,
            },
        )

        response.raise_for_status()
        return response

class CnesApiAdapter:
    # To forcando um pouco a barra usando Adapter aqui mas
    # eu aprendi e agora quero usar eh nois

    # Basicamente o endpoint /cnes/estabelecimentos aparenta limitar a resposta
    # a 20 estabelecimentos por requisicao, mesmo mudando o parametro 'limit'

    # Uma ideia seria realizar varias requisicoes com paginacao diferente
    # e concatenar as respostas

    # Ate agora nao levei rate limit, entao talvez essa seja a boa

    @staticmethod
    def request(tipo_de_unidade: int, codigo_municipio: int):
        offset = 0
        estabelecimentos = []
        while True:
            print(f"Página {int(offset/20 + 1)}")
            response = CnesApi.request(tipo_de_unidade, codigo_municipio.__str__()[:6], limit=20, offset=offset)

            CnesApiAdapter.json_concat(estabelecimentos, response)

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


    