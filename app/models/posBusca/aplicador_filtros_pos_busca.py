from app.models.estabelecimento.estabelecimento import Estabelecimento 
import app.models.posBusca.filtros_pos_busca as fpb

from typing import Any, Callable

mapa_filtros = { "estabelecimentos_proximos": fpb.filtrar_estabelecimentos_proximos, 
                "atendimento_24_horas": fpb.filtrar_atendimento_24_horas, 
                "atendimento_sus": fpb.filtrar_atendimento_sus, }

class AplicadorFiltrosPosBusca:

    def __init__(
        self,
        filtros: dict[str, bool] = None,
        campos_localizacao_usuario: dict[str, Any] = None,
        estabelecimentos: list[Estabelecimento] = None,
    ):
        self.filtros = filtros or {}
        self.campos_localizacao_usuario = campos_localizacao_usuario
        self.estabelecimentos = estabelecimentos or []

    def filtrar(self) -> list[Estabelecimento]:

        estabelecimentos = self.estabelecimentos

        for nome, ativo in self.filtros.items():
            if not ativo:
                continue

            filtro = mapa_filtros[nome]

            if nome == "estabelecimentos_proximos":
                if self.campos_localizacao_usuario is None:
                    raise ValueError(
                        "A localização do usuário é necessária para "
                        "filtrar estabelecimentos próximos."
                    )

                estabelecimentos = filtro(
                    estabelecimentos,
                    self.campos_localizacao_usuario
                )
            else:
                estabelecimentos = filtro(estabelecimentos)

        return estabelecimentos