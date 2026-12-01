from abc import ABC, abstractmethod
from app.models.estabelecimento.estabelecimento import Estabelecimento
from typing import Any
import app.models.settings as settings

from math import radians, sin, cos, sqrt, atan2

class InterfaceFiltro(ABC):

    @abstractmethod
    def filtrar(self, campos_localizacao_usuario: dict[str, Any]) -> list[Estabelecimento]:
        pass

class FiltroBase(InterfaceFiltro):

    def __init__(self, estabelecimentos: list[Estabelecimento]):
        self.estabelecimentos = estabelecimentos

    def filtrar(self, campos_localizacao_usuario: dict[str, Any]) -> list[Estabelecimento]:
        return self.estabelecimentos

class DecoratorFiltro(InterfaceFiltro):

    def __init__(self, filtro: InterfaceFiltro):
        self.filtro = filtro

class FiltroEstabelecimentosProximos(DecoratorFiltro):

    def filtrar(self, campos_localizacao_usuario: dict[str, Any]) -> list[Estabelecimento]:
        estabelecimentos = self.filtro.filtrar(campos_localizacao_usuario)

        estabelecimentos_filtrados = []
        user_latitude = campos_localizacao_usuario["latitude"]
        user_longitude = campos_localizacao_usuario["longitude"]

        max_distance_km = settings.distancia_maxima_estabelecimentos_proximos()
        earth_radius_km = 6371

        for estabelecimento in estabelecimentos:
            estabelecimento_latitude = estabelecimento["latitude_estabelecimento_decimo_grau"]
            estabelecimento_longitude = estabelecimento["longitude_estabelecimento_decimo_grau"]

            if not estabelecimento_longitude or not estabelecimento_latitude: continue

            lat1 = radians(user_latitude)
            lon1 = radians(user_longitude)
            lat2 = radians(estabelecimento_latitude)
            lon2 = radians(estabelecimento_longitude)

            delta_lat = lat2 - lat1
            delta_lon = lon2 - lon1

            a = (
                sin(delta_lat / 2) ** 2
                + cos(lat1) * cos(lat2) * sin(delta_lon / 2) ** 2
            )

            c = 2 * atan2(sqrt(a), sqrt(1 - a))

            distance_km = earth_radius_km * c

            if distance_km <= max_distance_km:
                estabelecimentos_filtrados.append(estabelecimento)

        return estabelecimentos_filtrados

class FiltroAtendimentoSUS(DecoratorFiltro):

    def filtrar(self, campos_localizacao_usuario: dict[str, Any]) -> list[Estabelecimento]:
        estabelecimentos = self.filtro.filtrar(campos_localizacao_usuario)
        return [e for e in estabelecimentos
                if e["estabelecimento_faz_atendimento_ambulatorial_sus"] == "SIM"]

class FiltroAtendimento24Horas(DecoratorFiltro):

    def filtrar(self, campos_localizacao_usuario: dict[str, Any]) -> list[Estabelecimento]:
        estabelecimentos = self.filtro.filtrar(campos_localizacao_usuario)
        return [e for e in estabelecimentos
                if "24 HORAS" in (e["descricao_turno_atendimento"] or "")]
