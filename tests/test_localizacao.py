from unittest.mock import Mock

import pytest

import app.models.localizacaoUsuario.estrategia_geocodificacao as coords
import app.models.localizacaoCidade.estrategia_localizacao_cidade as cidade
from app.models.localizacaoUsuario.fabrica_geocodificador import FabricaGeocodificador, ImpossivelLocalizar
from app.models.localizacaoCidade.fabrica_localizador_cidade import FabricaLocalizadorCidade
from app.models.parsing.config_busca import ConfigBusca

BRASIL_API = {"location": {"coordinates": {"latitude": "-23.55", "longitude": "-46.63"}},
              "ibge": {"city": "3550308"}}
MUNICIPIOS = [{"id": 3548500, "nome": "Santos"}, {"id": 3550308, "nome": "São Paulo"}]


def config(tipo, **campos):
    return ConfigBusca(tipo_localizacao_usuario=tipo, campos_localizacao_usuario=campos)


@pytest.mark.parametrize("tipo, classe", [
    ("localizacao_atual", coords.GeocodificadorLatLon),
    ("cep", coords.GeocodificadorCep),
    ("endereco", coords.GeocodificadorEndereco),
    ("cidade", coords.GeocodificadorCidade),
])
def test_fabrica_localizador(tipo, classe):
    assert isinstance(FabricaGeocodificador(config(tipo)).criar_geocodificador(), classe)


def test_fabrica_localizador_tipo_invalido():
    with pytest.raises(ImpossivelLocalizar):
        FabricaGeocodificador(config("tipo_invalido")).criar_geocodificador()


@pytest.mark.parametrize("tipo, classe", [
    ("localizacao_atual", cidade.LocalizadorLatLon),
    ("cep", cidade.LocalizadorCep),
    ("endereco", cidade.LocalizadorCidade),
    ("cidade", cidade.LocalizadorCidade),
])
def test_fabrica_localizador_cidade(tipo, classe):
    assert isinstance(FabricaLocalizadorCidade(config(tipo)).criar_localizador(), classe)


def test_latlon():
    assert coords.GeocodificadorLatLon(config("localizacao_atual", latitude=1.0, longitude=2.0)).localizar() == (1.0, 2.0)


def test_cep(monkeypatch, resposta):
    monkeypatch.setattr("requests.get", Mock(return_value=resposta(BRASIL_API)))
    assert coords.GeocodificadorCep(config("cep", cep="01001000")).localizar() == (-23.55, -46.63)
    assert cidade.LocalizadorCep({"cep": "01001000"}).localizar() == 3550308


@pytest.mark.parametrize("status", [404, 200])
def test_cep_nao_encontrado(monkeypatch, resposta, status):
    monkeypatch.setattr("requests.get", Mock(return_value=resposta({}, status)))
    with pytest.raises(coords.CepNaoEncontrado):
        coords.GeocodificadorCep(config("cep", cep="00000000")).localizar()
    with pytest.raises(cidade.CepNaoEncontrado):
        cidade.LocalizadorCep({"cep": "00000000"}).localizar()


def test_endereco(monkeypatch, resposta):
    get = Mock(return_value=resposta([{"lat": "-23.55", "lon": "-46.63"}]))
    monkeypatch.setattr("requests.get", get)
    campos = {"logradouro": "Praça da Sé", "numero": "1", "bairro": None, "cidade": "São Paulo", "estado": "SP"}
    assert coords.GeocodificadorEndereco(config("endereco", **campos)).localizar() == (-23.55, -46.63)
    assert get.call_args.kwargs["params"]["q"] == "Praça da Sé, 1, São Paulo, SP"


def test_endereco_nao_encontrado(monkeypatch, resposta):
    monkeypatch.setattr("requests.get", Mock(return_value=resposta([])))
    campos = {"logradouro": "", "numero": "0", "bairro": "", "cidade": "", "estado": ""}
    with pytest.raises(coords.EnderecoNaoEncontrado):
        coords.GeocodificadorEndereco(config("endereco", **campos)).localizar()


def test_localizador_cidade(monkeypatch):
    monkeypatch.setattr(cidade.IBGEApi, "request_uf", lambda uf: MUNICIPIOS)
    assert cidade.LocalizadorCidade({"cidade": "SAO PAULO", "estado": "SP"}).localizar() == 3550308
    with pytest.raises(cidade.ImpossivelLocalizarCidade):
        cidade.LocalizadorCidade({"cidade": "Atlântida", "estado": "SP"}).localizar()


def test_latlon_cidade(monkeypatch):
    monkeypatch.setattr(cidade.IBGEApi, "request_uf", lambda uf: MUNICIPIOS)
    assert cidade.LocalizadorLatLon({"latitude": -23.55, "longitude": -46.63}).localizar() == 3550308
    with pytest.raises(cidade.ImpossivelLocalizarCidade):
        cidade.LocalizadorLatLon({"latitude": 0, "longitude": 0}).localizar()
