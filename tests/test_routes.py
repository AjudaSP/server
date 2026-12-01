from unittest.mock import Mock

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_get_municipios(monkeypatch):
    monkeypatch.setattr("app.routers.estabelecimentos.IBGEApi.request_uf", lambda uf: [{"id": 1, "nome": uf}])
    r = client.get("/estabelecimentos/uf", params={"uf": "SP"})
    assert r.status_code == 200
    assert r.json() == [{"id": 1, "nome": "SP"}]


def test_get_estabelecimentos(monkeypatch):
    monkeypatch.setattr("app.routers.estabelecimentos.PaginadorCnesApi.request",
                        lambda tipo, cidade: {"estabelecimentos": [{"tipo": tipo, "cidade": cidade}]})
    r = client.get("/estabelecimentos/estabelecimentos", params={"tipo_unidade": 5, "cidade": 355030})
    assert r.status_code == 200
    assert r.json() == {"estabelecimentos": [{"tipo": 5, "cidade": 355030}]}


def test_buscar_por_cidade(monkeypatch, estab):
    municipios = [{"id": 3550308, "nome": "São Paulo"}, {"id": 3548500, "nome": "Santos"}]
    monkeypatch.setattr("app.models.APIs.ibge.IBGEApi.request_uf", lambda uf: municipios)
    consultas = []

    def cnes(tipo_de_unidade, codigo_municipio, filtros):
        consultas.append((tipo_de_unidade, codigo_municipio, filtros))
        return {"estabelecimentos": [estab(), estab(estabelecimento_faz_atendimento_ambulatorial_sus="NÃO")]}

    monkeypatch.setattr("app.models.pesquisador.PaginadorCnesApi.request", cnes)
    r = client.post("/forms/buscar", json={
        "tipo_ajuda": "nao_emergencial",
        "tipo_localizacao_usuario": "cidade", "cidade": "São Paulo", "estado": "SP",
        "abrangencia_busca": "outras_cidades", "cidades_interesse": [["Santos", "SP"]],
        "filtros": ["atendimento_sus", "centro_cirurgico"],
    })
    assert r.status_code == 200
    assert r.json() == [estab(), estab()]
    filtros = {"estabelecimento_possui_centro_cirurgico": 1}
    assert consultas == [(70, 3548500, filtros), (70, 3550308, filtros)]


def test_buscar_proximos_por_cep(monkeypatch, resposta, estab):
    brasil_api = {"location": {"coordinates": {"latitude": "-23.55", "longitude": "-46.63"}},
                  "ibge": {"city": "3550308"}}
    monkeypatch.setattr("requests.get", Mock(return_value=resposta(brasil_api)))
    santos = estab(latitude_estabelecimento_decimo_grau=-23.96, longitude_estabelecimento_decimo_grau=-46.33)
    monkeypatch.setattr("app.models.pesquisador.PaginadorCnesApi.request",
                        lambda **query: {"estabelecimentos": [estab(), santos]})
    r = client.post("/forms/buscar", json={
        "tipo_ajuda": "emergencial",
        "tipo_localizacao_usuario": "cep", "cep": "01001000",
        "abrangencia_busca": "somente_cidade",
        "filtros": ["estabelecimentos_proximos"],
    })
    assert r.status_code == 200
    assert r.json() == [estab()]


def test_buscar_proximos_por_localizacao_atual(monkeypatch, estab):
    monkeypatch.setattr("app.models.APIs.ibge.IBGEApi.request_uf", lambda uf: [{"id": 3550308, "nome": "São Paulo"}])
    santos = estab(latitude_estabelecimento_decimo_grau=-23.96, longitude_estabelecimento_decimo_grau=-46.33)
    monkeypatch.setattr("app.models.pesquisador.PaginadorCnesApi.request",
                        lambda codigo_municipio, **_: {"estabelecimentos": [estab(), santos] if codigo_municipio == 3550308 else []})
    r = client.post("/forms/buscar", json={
        "tipo_ajuda": "emergencial",
        "tipo_localizacao_usuario": "localizacao_atual", "latitude": -23.55, "longitude": -46.63,
        "abrangencia_busca": "somente_cidade",
        "filtros": ["estabelecimentos_proximos"],
    })
    assert r.status_code == 200
    assert r.json() == [estab()]


def test_buscar_formulario_invalido():
    r = client.post("/forms/buscar", json={"tipo_ajuda": "x"})
    assert r.status_code == 422
