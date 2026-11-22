from app.models.formParser import ConfigBusca
import app.models.estrategiaLocalizacao as localizacao
from app.models.fachadaPreBusca import FachadaPreBusca
from app.models.pesquisador import Pesquisador
from app.models.fachadaPosBusca import FachadaPosBusca

class ImpossivelLocalizar(Exception):
    """As informações fornecidas não foram suficientes para localizar o usuário."""

class MediadorPesquisa:

    def __init__(self, config: ConfigBusca):
        self.config = config

    def localizar(self):
        match self.config.tipo_localizacao:
            case "localizacao_atual":
                return (self.config.campos_localizacao["latitude"], self.config.campos_localizacao["longitude"])
            case "cep":
                localizador = localizacao.LocalizadorCep(self.config)
                return localizador.localizar()
            case "endereco":
                localizador = localizacao.LocalizadorEndereco(self.config)
                return localizador.localizar()
            case "cidade":
                raise ImpossivelLocalizar("Não é possível localizar a cidade fornecida.")

    def pesquisar(self):

        # Localizar o usuário, se necessário
        latitude, longitude = 0, 0

        if self.config.precisa_localizar:
            latitude, longitude = self.localizar()

        self.config.campos_localizacao["latitude"] = latitude
        self.config.campos_localizacao["longitude"] = longitude

        # Pré-busca
        query = FachadaPreBusca(self.config).filtrar()

        # Pesquisador
        estabelecimentos = Pesquisador(self.config, query).pesquisar()

        # Pós-busca
        estabelecimentos_filtrados = FachadaPosBusca(self.config, estabelecimentos).filtrar()

        return estabelecimentos_filtrados