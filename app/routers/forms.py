from fastapi import APIRouter
from app.classes.cnes import CnesApiAdapter
from app.classes.ibge import IBGEApi

router = APIRouter(
    prefix="/forms",
    tags=["forms"],
)

@router.get("/uf")
async def get_municipios(uf:str):
    return IBGEApi.request_uf(uf)

@router.get("/estabelecimentos")
async def get_estabelecimentos(tipo_unidade:int,cidade:int):
    return CnesApiAdapter.request(tipo_unidade,cidade)