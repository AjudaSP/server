from unittest.mock import Mock

import pytest

import app.models.localizacaoUsuario.estrategiaLocalizacao as coords
import app.models.localizacaoCidade.estrategiaLocalizacaoCidade as cidade
from app.models.localizacaoUsuario.fabricaLocalizador import FabricaLocalizador, ImpossivelLocalizar
from app.models.localizacaoCidade.fabricaLocalizadorCidade import FabricaLocalizadorCidade
from app.models.parsing.configBusca import ConfigBusca

BRASIL_API = {"location": {"coordinates": {"latitude": "-23.55", "longitude": "-46.63"}},
              "ibge": {"city": "3550308"}}
MUNICIPIOS = [{"id": 3548500, "nome": "Santos"}, {"id": 3550308, "nome": "São Paulo"}]


def config(tipo, **campos):
    return ConfigBusca(tipo_localizacao_usuario=tipo, campos_localizacao_usuario=campos)


@pytest.mark.parametrize("tipo, classe", [
    ("localizacao_atual", coords.LocalizadorLatLon),
    ("cep", coords.LocalizadorCep),
    ("endereco", coords.LocalizadorEndereco),
])
def test_fabrica_localizador(tipo, classe):
    assert isinstance(FabricaLocalizador(config(tipo)).criar_localizador(), classe)


def test_fabrica_localizador_nao_localiza_cidade():
    with pytest.raises(ImpossivelLocalizar):
        FabricaLocalizador(config("cidade")).criar_localizador()


@pytest.mark.parametrize("tipo, classe", [
    ("localizacao_atual", cidade.LocalizadorLatLon),
    ("cep", cidade.LocalizadorCep),
    ("endereco", cidade.LocalizadorCidade),
    ("cidade", cidade.LocalizadorCidade),
])
def test_fabrica_localizador_cidade(tipo, classe):
    assert isinstance(FabricaLocalizadorCidade(config(tipo)).criar_localizador(), classe)


def test_latlon():
    assert coords.LocalizadorLatLon(config("localizacao_atual", latitude=1.0, longitude=2.0)).localizar() == (1.0, 2.0)


def test_cep(monkeypatch, resposta):
    monkeypatch.setattr("requests.get", Mock(return_value=resposta(BRASIL_API)))
    assert coords.LocalizadorCep(config("cep", cep="01001000")).localizar() == (-23.55, -46.63)
    assert cidade.LocalizadorCep({"cep": "01001000"}).localizar() == 3550308


@pytest.mark.parametrize("status", [404, 200])
def test_cep_nao_encontrado(monkeypatch, resposta, status):
    monkeypatch.setattr("requests.get", Mock(return_value=resposta({}, status)))
    with pytest.raises(coords.CepNaoEncontrado):
        coords.LocalizadorCep(config("cep", cep="00000000")).localizar()
    with pytest.raises(cidade.CepNaoEncontrado):
        cidade.LocalizadorCep({"cep": "00000000"}).localizar()


def test_endereco(monkeypatch, resposta):
    get = Mock(return_value=resposta([{"lat": "-23.55", "lon": "-46.63"}]))
    monkeypatch.setattr("requests.get", get)
    campos = {"logradouro": "Praça da Sé", "numero": "1", "bairro": None, "cidade": "São Paulo", "estado": "SP"}
    assert coords.LocalizadorEndereco(config("endereco", **campos)).localizar() == (-23.55, -46.63)
    assert get.call_args.kwargs["params"]["q"] == "Praça da Sé, 1, São Paulo, SP"


def test_endereco_nao_encontrado(monkeypatch, resposta):
    monkeypatch.setattr("requests.get", Mock(return_value=resposta([])))
    campos = {"logradouro": "", "numero": "0", "bairro": "", "cidade": "", "estado": ""}
    with pytest.raises(coords.EnderecoNaoEncontrado):
        coords.LocalizadorEndereco(config("endereco", **campos)).localizar()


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
