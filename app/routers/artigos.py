
from fastapi import APIRouter, Query, Depends
from typing import Annotated

from app.models.artigos.artigos import Artigos
from app.models.artigos.repositorioArtigos import RepositorioArtigos
from app.dependencies import get_repositorio

router = APIRouter(
    prefix="/artigos",
    tags=["artigos"],
)


@router.get("/tag")
def get_lista_artigos(
    tags: Annotated[list[str] | None, Query()] = None,
    repositorio: RepositorioArtigos = Depends(get_repositorio)
):
    artigos = Artigos(repositorio)
    return artigos.filtrar(tags or [])


@router.get("/artigo")
def get_artigo(
    id: int,
    repositorio: RepositorioArtigos = Depends(get_repositorio)
):
    artigos = Artigos(repositorio)
    return artigos.buscar_artigo(id)
