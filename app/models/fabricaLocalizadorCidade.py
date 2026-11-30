import app.models.estrategiaLocalizacaoCidade as localizacao
from app.models.formParser import ConfigBusca

class ImpossivelLocalizarCidade(Exception):
    """As informações fornecidas não foram suficientes para a cidade do usuário."""

class FabricaLocalizadorCidade:

    def __init__(self, config: ConfigBusca):
        self.config = config

    def criar_localizador(self) -> localizacao.EstrategiaLocalizacao:
        estrategia = None

        match self.config.tipo_localizacao:
            case "localizacao_atual":
                estrategia = localizacao.LocalizadorLatLon(self.config)
            
            case "cep":
                estrategia = localizacao.LocalizadorCep(self.config)

            case "endereco":
                estrategia = localizacao.LocalizadorCidade(self.config)

            case "cidade":
                estrategia = localizacao.LocalizadorCidade(self.config)
            
            case _:
                raise ImpossivelLocalizarCidade("Não é possível localizar a cidade fornecida.")

        return estrategia