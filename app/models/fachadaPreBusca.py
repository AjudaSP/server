from app.models.formParser import ConfigBusca

mapa_filtros = {
    "centro_cirurgico": {"estabelecimento_possui_centro_cirurgico": 1},
    "centro_obstetrico": {"estabelecimento_possui_centro_obstetrico": 1},
}

class FachadaPreBusca:

    def __init__(self, config: ConfigBusca):
        self.config = config

    def filtrar(self) -> dict:
        query = {}
        for key, ativo in self.config.filtros_pre_busca.items():
            if ativo:
                query.update(mapa_filtros[key])
        return query
