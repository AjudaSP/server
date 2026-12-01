from pydantic import BaseModel, model_validator
from typing import Optional, List, Literal

class Cidade(BaseModel):
    cidade : Optional[str] = None
    estado : Optional[str] = None
    codigo : Optional[int] = None