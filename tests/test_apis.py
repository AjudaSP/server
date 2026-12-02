from unittest.mock import Mock

import pytest

from app.models.APIs.cnes import CnesApi, PaginadorCnesApi
from app.models.APIs.ibge import IBGEApi
from app.exceptions import NenhumMunicipio

from unittest.mock import Mock

def test_cnes_request(monkeypatch, resposta):
    get = Mock(return_value=resposta({}))
    monkeypatch.setattr("requests.get", get)

    CnesApi.request(
        5,
        355030,
        {"estabelecimento_possui_centro_cirurgico": 1},
        offset=40
    )

    get.assert_called_once_with(
        f"{CnesApi.BASE_URL}/estabelecimentos",
        params={
            "codigo_tipo_unidade": 5,
            "codigo_municipio": 355030,
            "limit": 20,
            "offset": 40,
            "estabelecimento_possui_centro_cirurgico": 1,
        },
        timeout=10,
    )


def test_paginador_cnes(monkeypatch, resposta):
    paginas = [[{"id": i} for i in range(20)], [{"id": 20}]]
    chamadas = []

    def cnes(tipo, codigo, filtros, limit, offset):
        chamadas.append((codigo, offset))
        return resposta({"estabelecimentos": paginas[offset // limit]})

    monkeypatch.setattr(CnesApi, "request", cnes)
    resultado = PaginadorCnesApi.request(5, 3550308)
    assert resultado == {"estabelecimentos": paginas[0] + paginas[1]}
    assert chamadas == [(355030, 0), (355030, 20)]  # código IBGE sem o dígito verificador


def test_ibge_request_uf(monkeypatch, resposta):
    municipios = [{"id": 3550308, "nome": "São Paulo", "microrregiao": {}}]
    monkeypatch.setattr("requests.get", Mock(return_value=resposta(municipios)))
    assert IBGEApi.request_uf("SP") == [{"id": 3550308, "nome": "São Paulo"}]


def test_ibge_uf_sem_municipios(monkeypatch, resposta):
    monkeypatch.setattr("requests.get", Mock(return_value=resposta([])))
    with pytest.raises(NenhumMunicipio):
        IBGEApi.request_uf("XX")
