from fastapi import APIRouter,Query
from app.models.artigos import Artigos,RepositorioArtigosJson
from typing import Annotated,Optional
import os
from dotenv import load_dotenv

router = APIRouter(
    prefix="/artigos",
    tags=["artigos"],
)

load_dotenv()

@router.get("/tag")
async def getListaArtigos(tags: Annotated[Optional[list[str]], Query()]=None):
    if tags is None:
        tags=[]
    caminho = os.getenv("caminho")
    artigos=Artigos(caminho,RepositorioArtigosJson())
    return artigos.filtrar(tags)

@router.get("/artigo")
async def getArtigo(id:int):
    caminho = os.getenv("caminho")
    artigos_json=Artigos(caminho,RepositorioArtigosJson())
    return artigos_json.buscarArtigo(id)
