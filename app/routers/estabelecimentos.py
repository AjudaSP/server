from fastapi import APIRouter
from app.models.APIs.cnes import PaginadorCnesApi
from app.models.APIs.ibge import IBGEApi

router = APIRouter(
    prefix="/estabelecimentos",
    tags=["estabelecimentos"],
)

@router.get("/uf")
async def get_municipios(uf : str):
    return IBGEApi.request_uf(uf)

@router.get("/estabelecimentos")
async def get_estabelecimentos(tipo_unidade : int, cidade : int):
    return PaginadorCnesApi.request(tipo_unidade, cidade)
