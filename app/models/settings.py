filtros_pre_busca_possiveis = [
        "centro_cirurgico",
        "centro_obstetrico"
        ]

filtros_pos_busca_possiveis = [
        "estabelecimentos_proximos",
        "atendimento_24_horas",
        "atendimento_sus",
        "atendimento_gratuito"
        ]

filtros_possiveis = filtros_pre_busca_possiveis + filtros_pos_busca_possiveis

geolocation_data_file = "data/BR_Municipios_2025.zip"

MAX_DISTANCE_CLOSE_ESTABLISHMENTS_KM = 5

def distancia_maxima_estabelecimentos_proximos():
    return MAX_DISTANCE_CLOSE_ESTABLISHMENTS_KM