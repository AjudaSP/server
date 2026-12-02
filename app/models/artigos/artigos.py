
from app.models.artigos.repositorioArtigos import RepositorioArtigos
from app.exceptions import ArtigoNaoEncontrado


class Artigos:

    def __init__(self, repositorio: RepositorioArtigos):
        self.artigos = repositorio.buscar_todos_artigos()

    def filtrar(self, tags: list[str]):
        lista = []
        set_tags = set(tags)

        for artigo in self.artigos:
            if set_tags.issubset(artigo["tags"]):
                lista.append(artigo)

        return sorted(
            lista,
            key=lambda p: p["data_adicao"],
            reverse=True
        )

    def buscar_artigo(self, id: int):
        for artigo in self.artigos:
            if int(artigo["id"]) == id:
                return artigo

        raise ArtigoNaoEncontrado()
