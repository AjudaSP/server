from typing import TypedDict, Any

class Estabelecimento(TypedDict):
    nome_fantasia: str
    codigo_cep_estabelecimento: str
    endereco_estabelecimento: str
    numero_estabelecimento: str
    bairro_estabelecimento: str
    numero_telefone_estabelecimento: str
    latitude_estabelecimento_decimo_grau: float
    longitude_estabelecimento_decimo_grau: float
    descricao_turno_atendimento: str
    estabelecimento_faz_atendimento_ambulatorial_sus: str
    estabelecimento_possui_centro_cirurgico: int
    estabelecimento_possui_centro_obstetrico: int
    estabelecimento_possui_centro_neonatal: int
    estabelecimento_possui_atendimento_hospitalar: int
    estabelecimento_possui_servico_apoio: int
    estabelecimento_possui_atendimento_ambulatorial: int