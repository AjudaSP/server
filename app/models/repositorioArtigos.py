import json
from pathlib import Path
from abc import abstractmethod, ABCMeta

class SingletonMeta(ABCMeta):
    _instances = {}
    def __call__(cls, *args, **kwargs):
        if cls not in cls._instances:
            instance = super().__call__(*args, **kwargs)
            cls._instances[cls] = instance
        return cls._instances[cls]

class RepositorioArtigos(metaclass=SingletonMeta):
    def __init__(self):
        self.artigos=[]

    @abstractmethod
    def buscarTodosArtigos(self,banco_de_artigos):
            pass

class RepositorioArtigosJson(RepositorioArtigos):
    
    def buscarTodosArtigos(self,banco_de_artigos):
            if self.artigos:
                return self.artigos                 
            diretorio=Path(banco_de_artigos)
            artigos=[]
            for caminho in sorted(diretorio.glob("*.json")):
                try:
                    with open(caminho, "r", encoding="utf-8") as f:
                        artigos.append(json.load(f))
                except json.JSONDecodeError as erro:
                    print(f"Erro ao ler {caminho.name}: {erro}")
            self.artigos=artigos
            return artigos
        