from fastapi import APIRouter
from fastapi.responses import HTMLResponse

router = APIRouter(
    prefix="/test",
    tags=["test"],
)

@router.get("/estabelecimentos", response_class=HTMLResponse)
async def home():
    with open("test_estabelecimentos.html", "r") as file:
        return file.read()