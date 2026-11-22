from fastapi import APIRouter
from app.schemas import form
from app.models.fachadaPesquisa import FachadaPesquisa

router = APIRouter(
    prefix="/forms",
    tags=["forms"],
)

@router.post("/buscar")
async def buscar_estabelecimentos(form_data: form.RespostaForm):
    return FachadaPesquisa.processar_formulario(form_data)
