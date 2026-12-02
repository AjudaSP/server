from app.models.localizacaoCidade.cidade import Cidade  

class ContextoPesquisa:
    def __init__(self):
        self.latitude = None
        self.longitude = None
        self.cidades_interesse : list[Cidade] = []