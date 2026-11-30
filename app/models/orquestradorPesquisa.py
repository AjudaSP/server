from app.models.estabelecimento import Estabelecimento
from app.models.fachadaPosBusca import FachadaPosBusca
from app.models.fachadaPreBusca import FachadaPreBusca
from app.models.fabricaLocalizador import FabricaLocalizador
from app.models.formParser import ConfigBusca
from app.models.pesquisador import Pesquisador

class OrquestradorPesquisa:

    def __init__(self, config: ConfigBusca):
        self.config = config
                
    def pesquisar(self) -> list[Estabelecimento]:

        # Localização do usuário
        if self.config.precisa_localizar:
            latitude, longitude = FabricaLocalizador(self.config).criar_localizador().localizar()
            self.config.campos_localizacao["latitude"] = latitude
            self.config.campos_localizacao["longitude"] = longitude

        # Pré-busca
        query = FachadaPreBusca(self.config).filtrar()

        # Pesquisador
        estabelecimentos = Pesquisador(self.config, query).pesquisar()

        # Pós-busca
        estabelecimentos_filtrados = FachadaPosBusca(self.config, estabelecimentos).filtrar()

        return estabelecimentos_filtrados
