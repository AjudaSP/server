from app.models.parsing.configBusca import ConfigBusca

mapa_filtros = {
    "centro_cirurgico": {"estabelecimento_possui_centro_cirurgico": 1},
    "centro_obstetrico": {"estabelecimento_possui_centro_obstetrico": 1},
}

class ConstrutorConsulta:

    def __init__(self, config: ConfigBusca):
        self.config = config

    def construir(self) -> dict:
        queries = []

        for _, _, codigo in self.config.get_cidades_interesse():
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
        tipo = self.config.get_buscarCAPS()

        if tipo:
            return 70

        return 5