import app.models.localizacaoCidade.estrategia_localizacao_cidade as localizacao
from app.models.parsing.form_parser import ConfigBusca

class ImpossivelLocalizarCodigoCidade(Exception):
    """As informações fornecidas não foram suficientes para a cidade do usuário."""

REGISTRO_LOCALIZADOR = {
    "localizacao_atual": localizacao.LocalizadorLatLon,
    "cep": localizacao.LocalizadorCep,
    "endereco": localizacao.LocalizadorCidade,
    "cidade": localizacao.LocalizadorCidade
}

class FabricaLocalizadorCidade:

    def __init__(self, config: ConfigBusca):
        self.config = config

    def criar_localizador(self) -> localizacao.EstrategiaLocalizacao:
        estrategia = REGISTRO_LOCALIZADOR.get(self.config.tipo_localizacao_usuario)

        if estrategia is None:
            raise ImpossivelLocalizarCodigoCidade("Não é possível localizar a cidade fornecida.")

        return estrategia(self.config.campos_localizacao_usuario)