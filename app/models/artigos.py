from app.models.repositorioArtigos import RepositorioArtigos,RepositorioArtigosJson

class ArtigoNaoEncontrado(Exception):
    """Não foi possivel de encontrar o artigo com o ID fornecido."""

class Artigos:
    def __init__(self,caminho:str,repositorio:RepositorioArtigos):
        self.artigos=repositorio.buscarTodosArtigos(caminho)

    def filtrar(self,tags):
            lista=[]
            set_tags=set(tags)
            for artigo in self.artigos:
                if set_tags.issubset(artigo["tags"]):
                    lista.append(artigo)
            return sorted(lista,key=lambda p: p["data_adicao"],reverse=True)

    def buscarArtigo(self, id):
        for artigo in self.artigos:
            if int(artigo["id"])==id:
                return artigo
        raise ArtigoNaoEncontrado
