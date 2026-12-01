from fastapi import APIRouter, Depends
from app.schemas import form
from app.models.parsing.form_parser import FormParser
from app.models.orquestrador_pesquisa import OrquestradorPesquisa

router = APIRouter(
    prefix="/forms",
    tags=["forms"],
)

@router.post("/buscar")
def buscar_estabelecimentos(
    form_data: form.RespostaForm,
):
    config = FormParser.parse(form_data)
    orquestrador = OrquestradorPesquisa(config)
    return orquestrador.pesquisar()
