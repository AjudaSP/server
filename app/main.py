
import logging
import os

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware

from requests import RequestException

from app.exceptions import ErroDominio
from .routers import forms, artigos

logger = logging.getLogger("uvicorn.error")

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=os.getenv(
        "DEV_BACKEND_CORS_ORIGINS",
        "http://localhost:5173,http://127.0.0.1:5173",
    ).split(","),
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(forms.router)
app.include_router(artigos.router)


# Exception handlers
@app.exception_handler(ErroDominio)
async def erro_dominio(request: Request, exc: ErroDominio):
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "detail": str(exc) or type(exc).__doc__
        },
    )


@app.exception_handler(RequestException)
async def servico_externo(request: Request, exc: RequestException):
    url = exc.request.url if exc.request is not None else "?"
    logger.error("Falha ao chamar serviço externo %s: %r", url, exc)    
    return JSONResponse(
        status_code=502,
        content={"detail": "Serviço externo indisponível."},
    )
