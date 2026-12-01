from app.models.parsing.config_busca import ConfigBusca
from app.models.settings import CODIGO_HOSPITAL, CODIGO_CAPS

mapa_filtros = {
    "centro_cirurgico": {"estabelecimento_possui_centro_cirurgico": 1},
    "centro_obstetrico": {"estabelecimento_possui_centro_obstetrico": 1},
}

class TradutorConsulta:

    def __init__(self, config: ConfigBusca):
        self.config = config

    def traduzir(self) -> dict:
        queries = []

        for cidade in self.config.get_cidades_interesse():
            codigo = cidade.codigo
            query = {
                "tipo_de_unidade": self.mapear_centros(),
                "codigo_municipio": codigo,
                "filtros": {}
            }

            for key, ativo in self.config.get_filtros_pre_busca().items():
                if ativo:
                    query["filtros"].update(mapa_filtros[key])

            queries.append(query)

        return queries

    def mapear_centros(self):
        tipo = self.config.get_buscar_CAPS()

        if tipo:
            return CODIGO_CAPS

        return CODIGO_HOSPITAL