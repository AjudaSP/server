from app.models.estabelecimento import Estabelecimento
from app.models.fachadaPosBusca import FachadaPosBusca
from app.models.construtorConsulta import ConstrutorConsulta
from app.models.fabricaLocalizador import FabricaLocalizador
from app.models.fabricaLocalizadorCidade import FabricaLocalizadorCidade
from app.models.formParser import ConfigBusca
from app.models.pesquisador import Pesquisador

class OrquestradorPesquisa:

    def __init__(self, config: ConfigBusca):
        self.config = config
                
    def pesquisar(self) -> list[Estabelecimento]:

        # Localização do usuário
        if self.config.precisa_localizar_posicao:
            latitude, longitude = FabricaLocalizador(self.config).criar_localizador().localizar()
            self.config.campos_localizacao["latitude"] = latitude
            self.config.campos_localizacao["longitude"] = longitude

        codigoCidade = FabricaLocalizadorCidade(self.config).criar_localizador().localizar()
        self.config.campos_localizacao["codigoCidade"] = codigoCidade

        # Pré-busca
        query = ConstrutorConsulta(self.config).construir()

        # Pesquisador
        estabelecimentos = Pesquisador(self.config, query).pesquisar()

        # Pós-busca
        estabelecimentos_filtrados = FachadaPosBusca(self.config, estabelecimentos).filtrar()

        return estabelecimentos_filtrados
