from typing import Any
from math import radians, sin, cos, sqrt, atan2

from app.models.estabelecimento.estabelecimento import Estabelecimento
import app.models.settings as settings


def filtrar_estabelecimentos_proximos(
    estabelecimentos: list[Estabelecimento],
    campos_localizacao_usuario: dict[str, Any],
) -> list[Estabelecimento]:

    user_latitude = campos_localizacao_usuario["latitude"]
    user_longitude = campos_localizacao_usuario["longitude"]

    max_distance_km = settings.MAX_DISTANCE_CLOSE_ESTABLISHMENTS_KM
    earth_radius_km = 6371

    estabelecimentos_filtrados = []

    lat1 = radians(user_latitude)
    lon1 = radians(user_longitude)

    for estabelecimento in estabelecimentos:

        latitude = estabelecimento[
            "latitude_estabelecimento_decimo_grau"
        ]
        longitude = estabelecimento[
            "longitude_estabelecimento_decimo_grau"
        ]

        if latitude is None or longitude is None:
            continue

        lat2 = radians(latitude)
        lon2 = radians(longitude)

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


def filtrar_atendimento_sus(
    estabelecimentos: list[Estabelecimento],
) -> list[Estabelecimento]:

    return [
        e for e in estabelecimentos
        if e["estabelecimento_faz_atendimento_ambulatorial_sus"] == "SIM"
    ]


def filtrar_atendimento_24_horas(
    estabelecimentos: list[Estabelecimento],
) -> list[Estabelecimento]:

    return [
        e for e in estabelecimentos
        if "24 HORAS" in (e["descricao_turno_atendimento"] or "")
    ]