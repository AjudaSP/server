from fastapi import APIRouter
from app.schemas import form
from app.models.fachadaPesquisa import FachadaPesquisa

router = APIRouter(
    prefix="/forms",
    tags=["forms"],
)

@router.post("/buscar")
async def buscar_estabelecimentos(form_data: form.RespostaForm):
    config = FachadaPesquisa.processar_formulario(form_data)
    return {"message": "Configuração de busca processada com sucesso.", "config": config.__dict__}
