import pytest

from app.models.parsing.config_busca import ConfiguracaoBusca
from app.models.parsing.form_parser import FormParser
from app.models.localizacaoCidade.cidade import Cidade


def test_tipo_ajuda_define_busca_caps(form):
    assert not FormParser.parse(form()).buscar_CAPS
    assert FormParser.parse(form(tipo_ajuda="nao_emergencial")).buscar_CAPS


@pytest.mark.parametrize("tipo, campos, esperado", [
    ("localizacao_atual", {"latitude": -23.5, "longitude": -46.6},
     {"latitude": -23.5, "longitude": -46.6, "cidade": "São Paulo", "estado": "SP"}),
    ("cep", {"cep": "01001000"}, {"cep": "01001000"}),
    ("cidade", {}, {"cidade": "São Paulo", "estado": "SP"}),
    ("endereco", {"logradouro": "Praça da Sé", "numero": "1", "bairro": "Sé"},
     {"logradouro": "Praça da Sé", "numero": "1", "bairro": "Sé", "cidade": "São Paulo", "estado": "SP"}),
])
def test_localizacao(form, tipo, campos, esperado):
    config = FormParser.parse(form(tipo_localizacao_usuario=tipo, **campos))
    assert config.tipo_localizacao_usuario == tipo
    assert config.campos_localizacao_usuario == esperado


@pytest.mark.parametrize("tipo, campos", [
    ("localizacao_atual", {}),
    ("cep", {}),
    ("cidade", {"cidade": None}),
    ("endereco", {"numero": "1"}),
])
def test_localizacao_incompleta(form, tipo, campos):
    with pytest.raises(ValueError):
        FormParser.parse(form(tipo_localizacao_usuario=tipo, **campos))


def test_cidades_interesse(form):
    assert FormParser.parse(form()).cidades_interesse == []
    config = FormParser.parse(form(
        abrangencia_busca="outras_cidades",
        cidades_interesse=[{"cidade": "Santos", "estado": "SP"}],
    ))
    assert config.cidades_interesse == [Cidade(cidade="Santos", estado="SP", codigo=None)]


def test_filtros(form):
    config = FormParser.parse(form(filtros=["centro_cirurgico", "atendimento_sus"]))
    assert config.filtros_pre_busca == {"centro_cirurgico": True, "centro_obstetrico": False}
    assert config.filtros_pos_busca["atendimento_sus"]
    assert not config.filtros_pos_busca["atendimento_24_horas"]


def test_proximos_precisa_localizar_usuario(form):
    assert FormParser.parse(form(filtros=["estabelecimentos_proximos"])).precisa_localizar_usuario
    atual = form(tipo_localizacao_usuario="localizacao_atual", latitude=0, longitude=0,
                 filtros=["estabelecimentos_proximos"])
    assert not FormParser.parse(atual).precisa_localizar_usuario


def test_valores_invalidos(form):
    with pytest.raises(ValueError):
        FormParser.parse_filtros(form().model_copy(update={"filtros": ["x"]}), ConfiguracaoBusca())
    with pytest.raises(ValueError):
        FormParser.parse_localizacao(form().model_copy(update={"tipo_localizacao_usuario": "x"}), ConfiguracaoBusca())
