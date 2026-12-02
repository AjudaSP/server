
import json

from pathlib import Path
from abc import ABC, abstractmethod

from app.exceptions import (
    DiretorioDeArtigosNaoEncontrado,
    DiretorioSemJson,
)


class RepositorioArtigos(ABC):

    @abstractmethod
    def buscar_todos_artigos(self) -> list[dict]:
        pass


class RepositorioArtigosJson(RepositorioArtigos):

    def __init__(self, banco_de_artigos: str | Path):
        self.diretorio = Path(banco_de_artigos)
        self.artigos: list[dict] | None = None

    def buscar_todos_artigos(self) -> list[dict]:

        # Return cached articles if already loaded
        if self.artigos is not None:
            return self.artigos

        if not self.diretorio.is_dir():
            raise DiretorioDeArtigosNaoEncontrado()

        artigos = []

        arquivos_json = sorted(self.diretorio.glob("*.json"))

        for caminho in arquivos_json:
            try:
                with caminho.open("r", encoding="utf-8") as arquivo:
                    artigos.append(json.load(arquivo))

            except json.JSONDecodeError as erro:
                print(f"Erro ao ler {caminho.name}: {erro}")

        if not artigos:
            raise DiretorioSemJson()

        self.artigos = artigos

        return self.artigos
