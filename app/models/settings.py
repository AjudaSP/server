# Configurações globais do sistema
filtros_pre_busca_possiveis = [
        "centro_cirurgico",
        "centro_obstetrico"
        ]

filtros_pos_busca_possiveis = [
        "estabelecimentos_proximos",
        "atendimento_24_horas",
        "atendimento_sus",
        ]

filtros_possiveis = filtros_pre_busca_possiveis + filtros_pos_busca_possiveis

# Caminho para o arquivo de dados de geolocalização dos municípios brasileiros
geolocation_data_file = "data/geolocation/BR_Municipios_2025.zip"

# Códigos de tipo de unidade
CODIGO_HOSPITAL = 5
CODIGO_CAPS = 70

# Distância máxima em km para considerar estabelecimentos próximos
MAX_DISTANCE_CLOSE_ESTABLISHMENTS_KM = 5

def distancia_maxima_estabelecimentos_proximos():
    return MAX_DISTANCE_CLOSE_ESTABLISHMENTS_KM