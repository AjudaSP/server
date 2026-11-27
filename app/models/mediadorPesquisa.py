from app.models.estabelecimento import Estabelecimento
import app.models.estrategiaLocalizacao as localizacao
from app.models.fachadaPosBusca import FachadaPosBusca
from app.models.fachadaPreBusca import FachadaPreBusca
from app.models.formParser import ConfigBusca
from app.models.pesquisador import Pesquisador

class ImpossivelLocalizar(Exception):
    """As informações fornecidas não foram suficientes para localizar o usuário."""

class MediadorPesquisa:

    def __init__(self, config: ConfigBusca):
        self.config = config

    def localizar(self) -> tuple[float, float]:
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
            case _:
                raise ImpossivelLocalizar("Não é possível localizar a cidade fornecida.")
                

    def pesquisar(self) -> list[Estabelecimento]:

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
