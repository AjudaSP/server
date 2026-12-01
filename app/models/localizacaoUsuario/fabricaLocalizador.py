import app.models.localizacaoUsuario.estrategiaLocalizacao as localizacao
from app.models.parsing.formParser import ConfigBusca

class ImpossivelLocalizar(Exception):
    """As informações fornecidas não foram suficientes para localizar o usuário."""

class FabricaLocalizador:

    def __init__(self, config: ConfigBusca):
        self.config = config

    def criar_localizador(self) -> localizacao.EstrategiaLocalizacao:
        estrategia = None

        match self.config.tipo_localizacao_usuario:
            case "localizacao_atual":
                estrategia = localizacao.LocalizadorLatLon(self.config)
            
            case "cep":
                estrategia = localizacao.LocalizadorCep(self.config)

            case "endereco":
                estrategia = localizacao.LocalizadorEndereco(self.config)

            case "cidade":
                raise ImpossivelLocalizar("Não é possível localizar a cidade fornecida.")
            
            case _:
                raise ImpossivelLocalizar("Não é possível localizar a cidade fornecida.")

        return estrategia