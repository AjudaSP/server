from app.models.parsing.config_busca import ConfiguracaoBusca
from app.models.localizacaoCidade.cidade import Cidade


def test_padroes_nao_compartilhados():
    a, b = ConfiguracaoBusca(), ConfiguracaoBusca()
    a.append_cidade_interesse(Cidade(cidade="Santos", estado="SP"))
    a.get_filtros_pos_busca()["atendimento_sus"] = True
    assert b.get_cidades_interesse() == []
    assert not b.get_filtros_pos_busca()["atendimento_sus"]


def test_cidades_interesse():
    config = ConfiguracaoBusca()
    config.append_cidade_interesse(Cidade(cidade="Santos", estado="SP"))
    config.append_cidade_interesse(Cidade(codigo=3550308))
    config.set_codigo_cidade_interesse("Santos", "SP", 3548500)
    assert config.get_cidades_interesse() == [
        Cidade(cidade="Santos", estado="SP", codigo=3548500),
        Cidade(codigo=3550308),
    ]


def test_latitude_longitude_usuario():
    config = ConfiguracaoBusca(campos_localizacao_usuario={"cep": "01001000"})
    config.set_latitude_longitude_usuario(-23.55, -46.63)
    assert config.get_campos_localizacao_usuario() == {"cep": "01001000", "latitude": -23.55, "longitude": -46.63}
