from pathlib import Path
from unittest.mock import Mock

import pytest

import app.models.settings as settings

# O GeolocationService carrega o mapa de municípios ao ser importado: nos testes, usa um mapa mínimo.
settings.geolocation_data_file = str(Path(__file__).parent / "municipios.geojson")

from app.schemas.form import RespostaForm  # noqa: E402


@pytest.fixture
def form():
    def criar(**campos):
        padrao = {
            "tipo_ajuda": "emergencial",
            "tipo_localizacao_usuario": "cidade",
            "cidade": "São Paulo",
            "estado": "SP",
            "abrangencia_busca": "somente_cidade",
        }
        return RespostaForm.model_validate(padrao | campos)
    return criar


@pytest.fixture
def estab():
    def criar(**campos):
        padrao = {
            "nome_fantasia": "UBS Sé",
            "latitude_estabelecimento_decimo_grau": -23.55,
            "longitude_estabelecimento_decimo_grau": -46.63,
            "descricao_turno_atendimento": "24 HORAS",
            "estabelecimento_faz_atendimento_ambulatorial_sus": "SIM",
        }
        return padrao | campos
    return criar


@pytest.fixture
def resposta():
    def criar(dados, status=200):
        return Mock(status_code=status, json=Mock(return_value=dados))
    return criar
