from typing import Callable

from app.models.estabelecimento.estabelecimento import Estabelecimento
import app.models.posBusca.filtros_pos_busca as fpb
from app.models.parsing.config_busca import ConfiguracaoBusca
from app.models.contexto_pesquisa import ContextoPesquisa


TipoFiltro = Callable[
    [list[Estabelecimento], dict | None],
    list[Estabelecimento]
]


def adaptar_filtro(filtro) -> TipoFiltro:
    def executar(
        estabelecimentos: list[Estabelecimento],
        localizacao: dict | None = None,
    ) -> list[Estabelecimento]:
        return filtro(estabelecimentos)

    return executar


mapa_filtros: dict[str, TipoFiltro] = {
    "estabelecimentos_proximos": fpb.filtrar_estabelecimentos_proximos,
    "atendimento_24_horas": adaptar_filtro(
        fpb.filtrar_atendimento_24_horas
    ),
    "atendimento_sus": adaptar_filtro(
        fpb.filtrar_atendimento_sus
    ),
}


class AplicadorFiltrosPosBusca:

    def __init__(
        self,
        config: ConfiguracaoBusca,
        contexto : ContextoPesquisa,
        estabelecimentos: list[Estabelecimento] | None = None,
    ):
        self.filtros = config.get_filtros_pos_busca()
        self.campos_localizacao_usuario = {
            "latitude": contexto.latitude,
            "longitude": contexto.longitude,
        }
        self.estabelecimentos = estabelecimentos or []

    def filtrar(self) -> list[Estabelecimento]:

        estabelecimentos = self.estabelecimentos

        for nome, ativo in self.filtros.items():

            if not ativo:
                continue

            if nome not in mapa_filtros:
                raise ValueError(f"Filtro desconhecido: {nome}")

            filtro = mapa_filtros[nome]

            if nome == "estabelecimentos_proximos":
                if (
                        self.campos_localizacao_usuario["latitude"] is None
                        or self.campos_localizacao_usuario["longitude"] is None
                    ):
                    raise ValueError(
                        "A localização do usuário é necessária para "
                        "filtrar estabelecimentos próximos."
                    )

            estabelecimentos = filtro(
                estabelecimentos,
                self.campos_localizacao_usuario,
            )

        return estabelecimentos