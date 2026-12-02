# Configurações globais do sistema
FILTROS_PRE_BUSCA_POSSIVEIS = [
        "centro_cirurgico",
        "centro_obstetrico"
        ]

FILTROS_POS_BUSCA_POSSIVEIS = [
        "estabelecimentos_proximos",
        "atendimento_24_horas",
        "atendimento_sus",
        ]

FILTROS_POSSIVEIS = FILTROS_PRE_BUSCA_POSSIVEIS + FILTROS_POS_BUSCA_POSSIVEIS

# Caminho para o arquivo de dados de geolocalização dos municípios brasileiros
GEOLOCATION_DATA_FILE = "data/geolocation/BR_Municipios_2025.zip"

# Códigos de tipo de unidade
CODIGO_HOSPITAL = 5
CODIGO_CAPS = 70

# Caminho artigos
CAMINHO_ARTIGOS = "data/artigos"

# Distância máxima em km para considerar estabelecimentos próximos
MAX_DISTANCE_CLOSE_ESTABLISHMENTS_KM = 5