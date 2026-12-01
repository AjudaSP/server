import app.models.localizacaoCidade.estrategiaLocalizacaoCidade as localizacao
from app.models.parsing.formParser import ConfigBusca

class ImpossivelLocalizarCidade(Exception):
    """As informações fornecidas não foram suficientes para a cidade do usuário."""

class FabricaLocalizadorCidade:

    def __init__(self, config: ConfigBusca):
        self.config = config

    def criar_localizador(self) -> localizacao.EstrategiaLocalizacao:
        estrategia = None

        match self.config.tipo_localizacao_usuario:
            case "localizacao_atual":
                estrategia = localizacao.LocalizadorLatLon(self.config.campos_localizacao_usuario)
            
            case "cep":
                estrategia = localizacao.LocalizadorCep(self.config.campos_localizacao_usuario)

            case "endereco":
                estrategia = localizacao.LocalizadorCidade(self.config.campos_localizacao_usuario)

            case "cidade":
                estrategia = localizacao.LocalizadorCidade(self.config.campos_localizacao_usuario)
            
            case _:
                raise ImpossivelLocalizarCidade("Não é possível localizar a cidade fornecida.")

        return estrategia