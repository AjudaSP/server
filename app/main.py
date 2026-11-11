from fastapi import FastAPI

from .routers import estabelecimentos, forms, test


app = FastAPI()

app.include_router(forms.router)
app.include_router(test.router)
app.include_router(estabelecimentos.router)