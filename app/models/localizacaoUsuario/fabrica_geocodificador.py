import app.models.localizacaoUsuario.estrategia_geocodificacao as geocod 
from app.models.parsing.form_parser import ConfiguracaoBusca
from app.exceptions import ImpossivelLocalizar

REGISTRO_GEOCODIFICADOR = { 
    "localizacao_atual": geocod.GeocodificadorLatLon, 
    "cep": geocod.GeocodificadorCep, 
    "endereco": geocod.GeocodificadorEndereco, 
    "cidade": geocod.GeocodificadorCidade, 
}

class FabricaGeocodificador:

    def __init__(self, config: ConfiguracaoBusca):
        self.config = config

    def criar_geocodificador(self) -> geocod.EstrategiaGeocodificacao:
        estrategia = REGISTRO_GEOCODIFICADOR.get(
            self.config.get_tipo_localizacao_usuario()
        )

        if estrategia is None:
            raise ImpossivelLocalizar(
                "Não é possível localizar a cidade fornecida."
            )

        return estrategia(self.config.get_campos_localizacao_usuario())
