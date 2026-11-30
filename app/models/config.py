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


MAX_DISTANCE_CLOSE_ESTABLISHMENTS_KM = 5000

def distancia_maxima_estabelecimentos_proximos():
    return MAX_DISTANCE_CLOSE_ESTABLISHMENTS_KM