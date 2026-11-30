from app.config import filtros_possiveis, filtros_pre_busca_possiveis, filtros_pos_busca_possiveis
from app.schemas.form import RespostaForm

from dataclasses import dataclass, field
from typing import Any, Iterable, List, Optional, Protocol

@dataclass
class ConfigBusca:
    buscarCAPS : bool = False
    campos_localizacao : dict[str, Any] = field(default_factory=dict)
    # cidades_interesse: Optional[List[tuple]] = None
    filtros_pos_busca : dict[str, bool] = field(default_factory=lambda: {filtro: False for filtro in filtros_pos_busca_possiveis})
    filtros_pre_busca : dict[str, bool] = field(default_factory=lambda: {filtro: False for filtro in filtros_pre_busca_possiveis})
    mesma_cidade : bool = False
    precisa_localizar_posicao : bool = False
    tipo_localizacao : Optional[str] = None

class FormParser:

    @staticmethod
    def parse(resposta_form: RespostaForm) -> ConfigBusca:

        config = ConfigBusca()

        # tipo_ajuda
        if resposta_form.tipo_ajuda != "emergencial":
            config.buscarCAPS = True

        # tipo_localizacao
        config = FormParser.parse_localizacao(resposta_form, config)

        # mesma_cidade
        config.mesma_cidade = resposta_form.abrangencia_busca == "somente_cidade"

        # cidades_interesse
        # if resposta_form.cidades_interesse and len(resposta_form.cidades_interesse) != 1:
        #    raise ValueError("O campo 'cidades_interesse' deve conter exatamente uma cidade.")
        #
        # config.cidades_interesse = resposta_form.cidades_interesse

        # filtros
        config = FormParser.parse_filtros(resposta_form, config)
        return config

    @staticmethod
    def parse_filtros(resposta_form: RespostaForm, config: ConfigBusca) -> ConfigBusca:

        if not resposta_form.filtros:
            return config

        # filtros
        for filtro in resposta_form.filtros:
            if filtro not in filtros_possiveis:
                raise ValueError(f"Filtro inválido: {filtro}. Filtros válidos são: {filtros_possiveis}")

        # filtros_pre_busca
        for filtro in filtros_pre_busca_possiveis:
            config.filtros_pre_busca[filtro] = filtro in resposta_form.filtros

        # filtros_pos_busca
        for filtro in filtros_pos_busca_possiveis:

            if filtro in resposta_form.filtros:
                config.filtros_pos_busca[filtro] = True

                if filtro == "estabelecimentos_proximos":
                    config.precisa_localizar_posicao = True

        return config

    @staticmethod
    def parse_localizacao(resposta_form: RespostaForm, config: ConfigBusca) -> ConfigBusca:

        # tipo_localizacao
        tipo_localizacao = resposta_form.tipo_localizacao
        if not(tipo_localizacao):
            raise ValueError("O campo 'tipo_localizacao' é obrigatório.")

        config.tipo_localizacao = tipo_localizacao
        match (tipo_localizacao):
            case "localizacao_atual":

                if (resposta_form.latitude is None or 
                    resposta_form.longitude is None):
                    raise ValueError("Os campos 'latitude' e 'longitude' são obrigatórios quando 'tipo_localizacao' é 'localizacao_atual'.")

                config.campos_localizacao = {
                    "latitude": float(resposta_form.latitude),
                    "longitude": float(resposta_form.longitude)
                }

                config.precisa_localizar_posicao = False
            
            case "cep":
                if not resposta_form.cep:
                    raise ValueError("O campo 'cep' é obrigatório quando 'tipo_localizacao' é 'cep'.")

                config.campos_localizacao = {
                    "cep": resposta_form.cep
                }

            case "cidade":
                if (not resposta_form.cidade or 
                    not resposta_form.estado):
                    raise ValueError("Os campos 'cidade' e 'estado' são obrigatórios quando 'tipo_localizacao' é 'cidade'.")

                config.campos_localizacao = {
                    "cidade": resposta_form.cidade,
                    "estado": resposta_form.estado
                }

            case "endereco":
                if (not resposta_form.numero or 
                    not resposta_form.bairro or 
                    not resposta_form.cidade or 
                    not resposta_form.estado):
                    raise ValueError("Os campos 'logradouro', 'numero', 'bairro', 'cidade' e 'estado' são obrigatórios quando 'tipo_localizacao' é 'endereco'.")

                config.campos_localizacao = {
                    "logradouro": resposta_form.logradouro,
                    "numero": resposta_form.numero,
                    "bairro": resposta_form.bairro,
                    "cidade": resposta_form.cidade,
                    "estado": resposta_form.estado
                }
            
            case _:
                raise ValueError(f"Valor inválido para 'tipo_localizacao': {tipo_localizacao}")

        return config
