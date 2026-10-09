from fastapi import FastAPI

from .routers import template,forms


app = FastAPI()

app.include_router(template.router)
app.include_router(forms.router)