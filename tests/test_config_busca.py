from app.models.parsing.configBusca import ConfigBusca


def test_padroes_nao_compartilhados():
    a, b = ConfigBusca(), ConfigBusca()
    a.append_cidade_interesse("Santos", "SP")
    a.get_filtros_pos_busca()["atendimento_sus"] = True
    assert b.get_cidades_interesse() == []
    assert not b.get_filtros_pos_busca()["atendimento_sus"]


def test_cidades_interesse():
    config = ConfigBusca()
    config.append_cidade_interesse("Santos", "SP")
    config.append_cidade_interesse(None, None, 3550308)
    config.set_codigo_cidade_interesse("Santos", "SP", 3548500)
    assert config.get_cidades_interesse() == [["Santos", "SP", 3548500], [None, None, 3550308]]


def test_latitude_longitude_usuario():
    config = ConfigBusca(campos_localizacao_usuario={"cep": "01001000"})
    config.set_latitude_longitude_usuario(-23.55, -46.63)
    assert config.get_campos_localizacao_usuario() == {"cep": "01001000", "latitude": -23.55, "longitude": -46.63}
