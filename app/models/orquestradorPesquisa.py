from app.models.estabelecimento.estabelecimento import Estabelecimento
from app.models.posBusca.fachadaPosBusca import FachadaPosBusca
from app.models.preBusca.construtorConsulta import ConstrutorConsulta
from app.models.localizacaoUsuario.fabricaLocalizador import FabricaLocalizador
from app.models.localizacaoCidade.fabricaLocalizadorCidade import FabricaLocalizadorCidade
from app.models.localizacaoCidade.estrategiaLocalizacaoCidade import LocalizadorCidade
from app.models.parsing.configBusca import ConfigBusca
from app.models.pesquisador import Pesquisador

class OrquestradorPesquisa:

    def __init__(self, config: ConfigBusca):
        self.config = config

    def pesquisar(self) -> list[Estabelecimento]:

        # Localização do usuário
        if self.config.get_precisa_localizar_usuario():
            latitude, longitude = FabricaLocalizador(self.config).criar_localizador().localizar()
            self.config.set_latitude_longitude_usuario(latitude, longitude)

        # Adiciona cidade do usuário à lista de cidades de interesse, caso não esteja presente
        codigoCidade = FabricaLocalizadorCidade(self.config).criar_localizador().localizar()
        self.config.append_cidade_interesse(None, None, codigoCidade)

        # Para cada cidade de interesse, se o código do município não estiver presente, 
        # localiza o código do município e atualiza a configuração
        for i in range(len(self.config.get_cidades_interesse())):
            cidade, estado, codigo = self.config.get_cidades_interesse()[i]

            if codigo: continue

            dados = {
                "cidade": cidade,
                "estado": estado
            }

            codigoCidade = LocalizadorCidade(dados).localizar()

            self.config.set_codigo_cidade_interesse(cidade, estado, codigoCidade)

        # Pré-busca
        queries = ConstrutorConsulta(self.config).construir()

        # Pesquisador
        estabelecimentos = []
        for query in queries:
            estabelecimentos.extend(Pesquisador(query).pesquisar())

        # Pós-busca
        estabelecimentos_filtrados = FachadaPosBusca(self.config.get_filtros_pos_busca(), 
                                                     self.config.get_campos_localizacao_usuario(),
                                                     estabelecimentos).filtrar()

        return estabelecimentos_filtrados
