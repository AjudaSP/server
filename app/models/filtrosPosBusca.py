from abc import ABC, abstractmethod
from app.models.estabelecimento import Estabelecimento

class TemplateFiltroBusca(ABC):

    @abstractmethod
    def filtrar(self) -> list[Estabelecimento]:
        pass

class FiltroBase(TemplateFiltroBusca):

    def __init__(self, estabelecimentos: list[Estabelecimento]):
        self.estabelecimentos = estabelecimentos

    def filtrar(self) -> list[Estabelecimento]:
        return self.estabelecimentos

class DecoratorFiltro(TemplateFiltroBusca):

    def __init__(self, filtro: TemplateFiltroBusca):
        self.filtro = filtro

class FiltroEstabelecimentosProximos(DecoratorFiltro):

    def filtrar(self) -> list[Estabelecimento]:
        estabelecimentos = self.filtro.filtrar()

        estabelecimentos_filtrados = estabelecimentos

        # Apply proximity filtering here
        return estabelecimentos_filtrados
