from app.models.estabelecimento import Estabelecimento
from app.models.formParser import ConfigBusca
import app.models.filtrosPosBusca as fpb

mapa_filtros = {
    "estabelecimentos_proximos": fpb.FiltroEstabelecimentosProximos,
    "atendimento_24_horas": fpb.FiltroAtendimento24Horas,
    "atendimento_sus": fpb.FiltroAtendimentoSUS,
    "atendimento_gratuito": fpb.FiltroAtendimentoSUS,
}

class FachadaPosBusca:

    def __init__(
        self,
        config: ConfigBusca,
        estabelecimentos: list[Estabelecimento]
    ):
        self.config = config
        self.estabelecimentos = estabelecimentos

    def filtrar(self) -> list[Estabelecimento]:

        filtro = fpb.FiltroBase(self.estabelecimentos)

        for key, ativo in self.config.filtros_pos_busca.items():
            if ativo:
                filtro = mapa_filtros[key](filtro)

        return filtro.filtrar(self.config)
