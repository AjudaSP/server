from app.models.parsing.config_busca import ConfiguracaoBusca
from app.models.localizacaoCidade.cidade import Cidade
from app.models.preBusca.tradutor_consulta import TradutorConsulta
from app.models.posBusca.aplicador_filtros_pos_busca import AplicadorFiltrosPosBusca
from app.models.pesquisador import Pesquisador
from app.models.contexto_pesquisa import ContextoPesquisa


def test_construtor_consulta():
    config = ConfiguracaoBusca(cidades_interesse=[
        Cidade(cidade="Santos", estado="SP", codigo=3548500),
        Cidade(codigo=3550308),
    ])
    config.filtros_pre_busca["centro_obstetrico"] = True
    filtros = {"estabelecimento_possui_centro_obstetrico": 1}
    assert TradutorConsulta(config).traduzir() == [
        {"tipo_de_unidade": 5, "codigo_municipio": 3548500, "filtros": filtros},
        {"tipo_de_unidade": 5, "codigo_municipio": 3550308, "filtros": filtros},
    ]


def test_construtor_consulta_caps():
    config = ConfiguracaoBusca(buscar_CAPS=True, cidades_interesse=[Cidade(codigo=3550308)])
    assert TradutorConsulta(config).traduzir()[0]["tipo_de_unidade"] == 70


def filtrar(estabelecimentos, *filtros, **localizacao):
    config = ConfiguracaoBusca()
    config.filtros_pos_busca = dict.fromkeys(filtros, True)
    config.campos_localizacao_usuario = localizacao or None
    contexto = ContextoPesquisa()
    contexto.latitude = localizacao.get("latitude")
    contexto.longitude = localizacao.get("longitude")
    return AplicadorFiltrosPosBusca(config, contexto, estabelecimentos).filtrar()


def test_sem_filtros(estab):
    estabelecimentos = [estab(), estab(estabelecimento_faz_atendimento_ambulatorial_sus="NÃO")]
    assert filtrar(estabelecimentos) == estabelecimentos


def test_filtro_sus(estab):
    sus, privado = estab(), estab(estabelecimento_faz_atendimento_ambulatorial_sus="NÃO")
    assert filtrar([sus, privado], "atendimento_sus") == [sus]


def test_filtro_24_horas(estab):
    h24 = estab()
    outros = [estab(descricao_turno_atendimento="MANHÃ"), estab(descricao_turno_atendimento=None)]
    assert filtrar([h24, *outros], "atendimento_24_horas") == [h24]


def test_filtro_proximos(estab):
    perto = estab()
    santos = estab(latitude_estabelecimento_decimo_grau=-23.96, longitude_estabelecimento_decimo_grau=-46.33)
    sem_coordenada = estab(latitude_estabelecimento_decimo_grau=None)
    resultado = filtrar([perto, santos, sem_coordenada], "estabelecimentos_proximos", latitude=-23.56, longitude=-46.64)
    assert resultado == [perto]


def test_filtros_combinados(estab):
    ok = estab()
    estabelecimentos = [ok, estab(descricao_turno_atendimento="TARDE"),
                        estab(estabelecimento_faz_atendimento_ambulatorial_sus="NÃO")]
    assert filtrar(estabelecimentos, "atendimento_sus", "atendimento_24_horas") == [ok]


def test_pesquisador_mantem_apenas_campos_do_estabelecimento(monkeypatch, estab):
    consultas = []

    def cnes(**query):
        consultas.append(query)
        return {"estabelecimentos": [estab(campo_desconhecido=1)]}

    monkeypatch.setattr("app.models.pesquisador.PaginadorCnesApi.request", cnes)
    query = {"tipo_de_unidade": 5, "codigo_municipio": 3550308, "filtros": {}}
    assert Pesquisador(query).pesquisar() == [estab()]
    assert consultas == [query]
