import os

from functools import lru_cache

from app.models.artigos.repositorioArtigos import RepositorioArtigos, RepositorioArtigosJson

from app.models.settings import CAMINHO_ARTIGOS

@lru_cache
def get_repositorio() -> RepositorioArtigos:
    return RepositorioArtigosJson(CAMINHO_ARTIGOS)