from app.models.estabelecimento import Estabelecimento
from app.models.fachadaPosBusca import FachadaPosBusca
from app.models.construtorConsulta import ConstrutorConsulta
from app.models.fabricaLocalizador import FabricaLocalizador
from app.models.fabricaLocalizadorCidade import FabricaLocalizadorCidade
from app.models.estrategiaLocalizacaoCidade import LocalizadorCidade
from app.models.formParser import ConfigBusca
from app.models.pesquisador import Pesquisador

class OrquestradorPesquisa:

    def __init__(self, config: ConfigBusca):
        self.config = config
                
    def pesquisar(self) -> list[Estabelecimento]:

        # Localização do usuário
        if self.config.precisa_localizar_usuario:
            latitude, longitude = FabricaLocalizador(self.config).criar_localizador().localizar()
            self.config.campos_localizacao_usuario["latitude"] = latitude
            self.config.campos_localizacao_usuario["longitude"] = longitude

        codigoCidade = FabricaLocalizadorCidade(self.config).criar_localizador().localizar()
        self.config.cidades_interesse.append([None, None, codigoCidade])

        for i in range(len(self.config.cidades_interesse)):
            cidade, estado, codigo = self.config.cidades_interesse[i]

            if codigo: continue

            dados = {
                "cidade": cidade,
                "estado": estado
            }

            codigoCidade = LocalizadorCidade(dados).localizar()

            self.config.cidades_interesse[i][2] = codigoCidade

        # Pré-busca
        queries = ConstrutorConsulta(self.config).construir()

        # Pesquisador
        estabelecimentos = []
        for query in queries:
            estabelecimentos.extend(Pesquisador(self.config, query).pesquisar())

        # Pós-busca
        estabelecimentos_filtrados = FachadaPosBusca(self.config, estabelecimentos).filtrar()

        return estabelecimentos_filtrados
