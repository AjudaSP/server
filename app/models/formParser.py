from app.models.settings import filtros_possiveis, filtros_pre_busca_possiveis, filtros_pos_busca_possiveis
from app.schemas.form import RespostaForm

from dataclasses import dataclass, field
from typing import Any, Iterable, List, Optional, Protocol

@dataclass
class ConfigBusca:
    buscarCAPS : bool = False
    campos_localizacao_usuario : dict[str, Any] = field(default_factory=dict)
    filtros_pos_busca : dict[str, bool] = field(default_factory=lambda: {filtro: False for filtro in filtros_pos_busca_possiveis})
    filtros_pre_busca : dict[str, bool] = field(default_factory=lambda: {filtro: False for filtro in filtros_pre_busca_possiveis})
    cidades_interesse: list[list[str, str, str | None]] = field(default_factory=list)
    precisa_localizar_usuario : bool = False
    tipo_localizacao_usuario : Optional[str] = None

class FormParser:

    @staticmethod
    def parse(resposta_form: RespostaForm) -> ConfigBusca:

        config = ConfigBusca()

        # tipo_ajuda
        if resposta_form.tipo_ajuda != "emergencial":
            config.buscarCAPS = True

        # tipo_localizacao_usuario
        config = FormParser.parse_localizacao(resposta_form, config)

        # mesma_cidade
        if resposta_form.abrangencia_busca != "somente_cidade":
            for (cidade, estado) in resposta_form.cidades_interesse:
                config.cidades_interesse.append([cidade, estado, None]) 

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

                if (filtro == "estabelecimentos_proximos" and
                    config.tipo_localizacao_usuario != "localizacao_atual"):
                    config.precisa_localizar_usuario = True

        return config

    @staticmethod
    def parse_localizacao(resposta_form: RespostaForm, config: ConfigBusca) -> ConfigBusca:

        # tipo_localizacao_usuario
        tipo_localizacao_usuario = resposta_form.tipo_localizacao_usuario
        if not(tipo_localizacao_usuario):
            raise ValueError("O campo 'tipo_localizacao_usuario' é obrigatório.")

        config.tipo_localizacao_usuario = tipo_localizacao_usuario
        match (tipo_localizacao_usuario):
            case "localizacao_atual":

                if (resposta_form.latitude is None or 
                    resposta_form.longitude is None):
                    raise ValueError("Os campos 'latitude' e 'longitude' são obrigatórios quando 'tipo_localizacao_usuario' é 'localizacao_atual'.")

                config.campos_localizacao_usuario = {
                    "latitude": float(resposta_form.latitude),
                    "longitude": float(resposta_form.longitude),
                    "cidade": resposta_form.cidade,
                    "estado": resposta_form.estado
                }
            
            case "cep":
                if not resposta_form.cep:
                    raise ValueError("O campo 'cep' é obrigatório quando 'tipo_localizacao_usuario' é 'cep'.")

                config.campos_localizacao_usuario = {
                    "cep": resposta_form.cep
                }

            case "cidade":
                if (not resposta_form.cidade or 
                    not resposta_form.estado):
                    raise ValueError("Os campos 'cidade' e 'estado' são obrigatórios quando 'tipo_localizacao_usuario' é 'cidade'.")

                config.campos_localizacao_usuario = {
                    "cidade": resposta_form.cidade,
                    "estado": resposta_form.estado
                }

            case "endereco":
                if (not resposta_form.numero or 
                    not resposta_form.bairro or 
                    not resposta_form.cidade or 
                    not resposta_form.estado):
                    raise ValueError("Os campos 'logradouro', 'numero', 'bairro', 'cidade' e 'estado' são obrigatórios quando 'tipo_localizacao_usuario' é 'endereco'.")

                config.campos_localizacao_usuario = {
                    "logradouro": resposta_form.logradouro,
                    "numero": resposta_form.numero,
                    "bairro": resposta_form.bairro,
                    "cidade": resposta_form.cidade,
                    "estado": resposta_form.estado
                }
            
            case _:
                raise ValueError(f"Valor inválido para 'tipo_localizacao_usuario': {tipo_localizacao_usuario}")

        return config
