
import random
from typing import TypedDict
from faker import Faker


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


fake = Faker("pt_BR")


def gerar_estabelecimento() -> Estabelecimento:
    hospitalar = random.choice([0, 1])

    return {
        "nome_fantasia": random.choice([
            f"Hospital {fake.last_name()}",
            f"Clínica {fake.last_name()}",
            f"Centro Médico {fake.last_name()}",
            f"Unidade de Saúde {fake.city()}",
        ]),
        "codigo_cep_estabelecimento": fake.postcode(),
        "endereco_estabelecimento": fake.street_name(),
        "numero_estabelecimento": str(random.randint(1, 2000)),
        "bairro_estabelecimento": fake.bairro(),
        "numero_telefone_estabelecimento": fake.phone_number(),
        "latitude_estabelecimento_decimo_grau": float(
            fake.latitude()
        ),
        "longitude_estabelecimento_decimo_grau": float(
            fake.longitude()
        ),
        "descricao_turno_atendimento": random.choice([
            "MANHÃ",
            "TARDE",
            "NOITE",
            "MANHÃ/TARDE",
            "24 HORAS",
        ]),
        "estabelecimento_faz_atendimento_ambulatorial_sus": random.choice([
            "SIM",
            "NÃO",
        ]),
        "estabelecimento_possui_centro_cirurgico": random.randint(0, hospitalar),
        "estabelecimento_possui_centro_obstetrico": random.randint(0, hospitalar),
        "estabelecimento_possui_centro_neonatal": random.randint(0, hospitalar),
        "estabelecimento_possui_atendimento_hospitalar": hospitalar,
        "estabelecimento_possui_servico_apoio": random.randint(0, 1),
        "estabelecimento_possui_atendimento_ambulatorial": random.randint(0, 1),
    }


def gerar_estabelecimentos(quantidade: int = 10) -> list[Estabelecimento]:
    return [
        gerar_estabelecimento()
        for _ in range(quantidade)
    ]


# Example
estabelecimentos = gerar_estabelecimentos(50)
