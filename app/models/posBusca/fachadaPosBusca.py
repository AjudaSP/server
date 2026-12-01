from app.models.estabelecimento.estabelecimento import Estabelecimento
import app.models.posBusca.filtrosPosBusca as fpb
from typing import Any

mapa_filtros = {
    "estabelecimentos_proximos": fpb.FiltroEstabelecimentosProximos,
    "atendimento_24_horas": fpb.FiltroAtendimento24Horas,
    "atendimento_sus": fpb.FiltroAtendimentoSUS,
    "atendimento_gratuito": fpb.FiltroAtendimentoSUS,
}

class FachadaPosBusca:

    def __init__(
        self,
        filtros: dict[str, bool] = None,
        campos_localizacao_usuario: dict[str, Any] = None,
        estabelecimentos: list[Estabelecimento] = [],
    ):
        self.filtros = filtros
        self.campos_localizacao_usuario = campos_localizacao_usuario
        self.estabelecimentos = estabelecimentos

    def filtrar(self) -> list[Estabelecimento]:

        filtro = fpb.FiltroBase(self.estabelecimentos)

        for key, ativo in self.filtros.items():
            if ativo:
                filtro = mapa_filtros[key](filtro)

        return filtro.filtrar(self.campos_localizacao_usuario)
