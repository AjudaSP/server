from app.models.formParser import ConfigBusca

class Pesquisador:
    def __init__(self, config : ConfigBusca, query : dict):
        self.config = config
        self.query = query

    def pesquisar(self):

        from app.models.geradorEstabelecimentos import gerar_estabelecimentos
        return gerar_estabelecimentos(100)
