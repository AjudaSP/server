from fastapi import APIRouter
from app.schemas import form

router = APIRouter(
    prefix="/forms",
    tags=["forms"],
)

@router.post("/buscar")
async def buscar_estabelecimentos(form_data: form.RespostaForm):
    # Process the form data and perform the search
    pass
