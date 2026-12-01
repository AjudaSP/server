from fastapi import APIRouter, Depends
from app.schemas import form
from app.models.parsing.formParser import FormParser
from app.models.orquestradorPesquisa import OrquestradorPesquisa

router = APIRouter(
    prefix="/forms",
    tags=["forms"],
)

@router.post("/buscar")
async def buscar_estabelecimentos(
    form_data: form.RespostaForm,
):
    config = FormParser.parse(form_data)
    orquestrador = OrquestradorPesquisa(config)
    return orquestrador.pesquisar()
