from app.models.estabelecimento.estabelecimento import Estabelecimento 
from app.models.posBusca.aplicador_filtros_pos_busca import AplicadorFiltrosPosBusca 
from app.models.preBusca.tradutor_consulta import TradutorConsulta 
from app.models.localizacaoUsuario.fabrica_geocodificador import FabricaGeocodificador 
from app.models.localizacaoCidade.fabrica_localizador_cidade import FabricaLocalizadorCidade 
from app.models.localizacaoCidade.estrategia_localizacao_cidade import LocalizadorCidade 
from app.models.parsing.config_busca import ConfiguracaoBusca 
from app.models.pesquisador import Pesquisador
from app.models.localizacaoCidade.cidade import Cidade  
from app.models.contexto_pesquisa import ContextoPesquisa

class OrquestradorPesquisa:
    def __init__(self, config: ConfiguracaoBusca):
        self.config = config
        self.contexto = ContextoPesquisa()

    def pesquisar(self) -> list[Estabelecimento]:
        self._localizar_usuario()
        self._resolver_cidades()

        estabelecimentos = self._buscar()

        return self._filtrar(estabelecimentos)

    def _localizar_usuario(self):
        if not self.config.get_precisa_localizar_usuario():
            return

        latitude, longitude = (
            FabricaGeocodificador(self.config)
            .criar_geocodificador()
            .localizar()
        )

        # latitude, longitude
        self.contexto.latitude = latitude
        self.contexto.longitude = longitude

    def _resolver_cidades(self):

        # Resolve os códigos das cidades de interesse
        for cidade in self.config.get_cidades_interesse():

            if cidade.codigo:
                continue

            codigo_cidade = LocalizadorCidade(vars(cidade)).localizar()
            self.contexto.cidades_interesse.append(Cidade(
                cidade=cidade.cidade,
                estado=cidade.estado,
                codigo=codigo_cidade
            ))

        # Localiza o código da cidade do usuário
        codigo_cidade_usuario = (
            FabricaLocalizadorCidade(self.config)
            .criar_localizador()
            .localizar()
        )

        cidades = self.contexto.cidades_interesse

        # Remove cidades duplicadas, preservando a ordem
        cidades_unicas = []
        codigos_existentes = set()

        for cidade in cidades:
            if cidade.codigo in codigos_existentes:
                continue

            cidades_unicas.append(cidade)
            codigos_existentes.add(cidade.codigo)

        # Adiciona a cidade do usuário somente se ainda não existir
        if codigo_cidade_usuario not in codigos_existentes:
            cidades_unicas.append(Cidade(
                                cidade=None,
                                estado=None,
                                codigo=codigo_cidade_usuario
                            ))

        self.contexto.cidades_interesse = cidades_unicas

    def _buscar(self) -> list[Estabelecimento]:
        queries = TradutorConsulta(self.config, self.contexto).traduzir()

        estabelecimentos = []

        for query in queries:
            estabelecimentos.extend(
                Pesquisador(query).pesquisar()
            )

        return estabelecimentos

    def _filtrar(
        self,
        estabelecimentos: list[Estabelecimento]
    ) -> list[Estabelecimento]:

        return AplicadorFiltrosPosBusca(
            self.config,
            self.contexto,
            estabelecimentos
        ).filtrar()
