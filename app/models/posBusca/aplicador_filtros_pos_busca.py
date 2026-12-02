
from functools import partial
from typing import Callable

from app.models.estabelecimento.estabelecimento import Estabelecimento
import app.models.posBusca.filtros_pos_busca as fpb
from app.models.parsing.config_busca import ConfigBusca


def adaptar_filtro(filtro):
    def executar(
        estabelecimentos: list[Estabelecimento],
        localizacao: dict | None
    ) -> list[Estabelecimento]:
        return filtro(estabelecimentos)

    return executar

mapa_filtros: dict[
    str,
    Callable[
        [list[Estabelecimento], dict | None],
        list[Estabelecimento]
    ]
] = {
    "estabelecimentos_proximos": fpb.filtrar_estabelecimentos_proximos,
    "atendimento_24_horas": adaptar_filtro(fpb.filtrar_atendimento_24_horas),
    "atendimento_sus": adaptar_filtro(fpb.filtrar_atendimento_sus),
}


class AplicadorFiltrosPosBusca:

    def __init__(
        self,
        config: ConfigBusca,
        estabelecimentos: list[Estabelecimento] | None = None,
    ):
        self.filtros = config.get_filtros_pos_busca()
        self.campos_localizacao_usuario = (
            config.get_campos_localizacao_usuario()
        )
        self.estabelecimentos = estabelecimentos or []

    def filtrar(self) -> list[Estabelecimento]:

        estabelecimentos = self.estabelecimentos

        for nome, ativo in self.filtros.items():

            if not ativo:
                continue

            filtro = mapa_filtros[nome]

            if nome == "estabelecimentos_proximos" and (
                self.campos_localizacao_usuario is None
            ):
                raise ValueError(
                    "A localização do usuário é necessária para "
                    "filtrar estabelecimentos próximos."
                )

            estabelecimentos = filtro(
                estabelecimentos,
                self.campos_localizacao_usuario
            )

        return estabelecimentos
