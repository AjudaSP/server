from pydantic import BaseModel, model_validator
from typing import Optional, List, Literal

class CidadeForm(BaseModel):
    cidade : Optional[str] = None
    estado : Optional[str] = None
    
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

    cidades_interesse: Optional[List[CidadeForm]] = None

    # Etapa 4 — Filtros e preferências
    filtros: Optional[List[
        Literal[
            "atendimento_24_horas",
            "atendimento_sus",
            "estabelecimentos_proximos",
            "centro_cirurgico",
            "centro_obstetrico"
        ]
    ]] = None

    @model_validator(mode="after")
    def validar_formulario(self):

        match self.tipo_localizacao_usuario:

            case "localizacao_atual":
                if self.latitude is None or self.longitude is None:
                    raise ValueError(
                        "Latitude e longitude são obrigatórias."
                    )

            case "cep":
                if not self.cep:
                    raise ValueError("CEP é obrigatório.")

            case "cidade":
                if not self.cidade or not self.estado:
                    raise ValueError("Cidade e estado são obrigatórios.")

            case "endereco":
                if (
                    not self.numero
                    or not self.bairro
                    or not self.cidade
                    or not self.estado
                ):
                    raise ValueError(
                        "Logradouro, número, bairro, cidade e estado "
                        "são obrigatórios."
                    )

        return self