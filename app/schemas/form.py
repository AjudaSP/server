from pydantic import BaseModel
from typing import Optional, List, Literal


class RespostaForm(BaseModel):
    
    # Etapa 1 — Sobre a necessidade
    quem_precisa_de_ajuda: Optional[
        Literal[
            "eu_mesmo",
            "alguem_proximo",
            "pessoa_desconhecida",
            "prefiro_nao_informar"
        ]
    ] = None

    tipo_ajuda: Literal[
        "emergencial",
        "nao_emergencial"
    ]

    # Etapa 2 — Localização
    tipo_localizacao_usuario: Literal[
        "localizacao_atual",
        "cep",
        "endereco",
        "cidade"
    ]

    cep: Optional[str] = None
    logradouro: Optional[str] = None
    numero: Optional[str] = None
    bairro: Optional[str] = None
    cidade: Optional[str] = None
    estado: Optional[str] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None

    # Etapa 3 — Área de busca
    abrangencia_busca: Literal[
        "somente_cidade",
        "outras_cidades"
    ]

    cidades_interesse: Optional[List[list[str, str]]] = None

    # Etapa 4 — Filtros e preferências
    filtros: Optional[List[
        Literal[
            "atendimento_24_horas",
            "atendimento_sus",
            "atendimento_gratuito",
            "estabelecimentos_proximos",
            "centro_cirurgico",
            "centro_obstetrico"
        ]
    ]] = None