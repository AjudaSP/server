from app.models.settings import FILTROS_POSSIVEIS, FILTROS_PRE_BUSCA_POSSIVEIS, FILTROS_POS_BUSCA_POSSIVEIS
from typing import Any, Optional
from app.models.localizacaoCidade.cidade import Cidade

class ConfiguracaoBusca:
    def __init__(
        self,
        buscar_CAPS: bool = False,
        campos_localizacao_usuario: dict[str, Any] = None,
        filtros_pos_busca: dict[str, bool] = None,
        filtros_pre_busca: dict[str, bool] = None,
        cidades_interesse: list[Cidade] = None,
        precisa_localizar_usuario: bool = False,
        tipo_localizacao_usuario: Optional[str] = None,
    ):
        self.buscar_CAPS = buscar_CAPS
        self.campos_localizacao_usuario = campos_localizacao_usuario or {}

        self.filtros_pos_busca = filtros_pos_busca or {
            filtro: False for filtro in FILTROS_POS_BUSCA_POSSIVEIS
        }

        self.filtros_pre_busca = filtros_pre_busca or {
            filtro: False for filtro in FILTROS_PRE_BUSCA_POSSIVEIS
        }

        self.cidades_interesse = cidades_interesse or []
        self.precisa_localizar_usuario = precisa_localizar_usuario
        self.tipo_localizacao_usuario = tipo_localizacao_usuario

    
    def get_buscar_CAPS(self):
        return self.buscar_CAPS

    def set_buscar_CAPS(self, value):
        self.buscar_CAPS = value


    def get_campos_localizacao_usuario(self):
        return self.campos_localizacao_usuario

    def set_campos_localizacao_usuario(self, value):
        self.campos_localizacao_usuario = value

    def set_latitude_longitude_usuario(self, latitude: float, longitude: float):
        self.campos_localizacao_usuario["latitude"] = latitude
        self.campos_localizacao_usuario["longitude"] = longitude


    def get_filtros_pos_busca(self):
        return self.filtros_pos_busca

    def set_filtros_pos_busca(self, value):
        self.filtros_pos_busca = value


    def get_filtros_pre_busca(self):
        return self.filtros_pre_busca

    def set_filtros_pre_busca(self, value):
        self.filtros_pre_busca = value


    def get_cidades_interesse(self):
        return self.cidades_interesse

    def set_cidades_interesse(self, value):
        self.cidades_interesse = value

    def append_cidade_interesse(self, cidade : Cidade):
        self.cidades_interesse.append(cidade)

    def set_codigo_cidade_interesse(self, cidade : str, estado : str, codigo: str):
        for cidade_interesse in self.cidades_interesse:
            if cidade_interesse.cidade == cidade and cidade_interesse.estado == estado:
                cidade_interesse.codigo = codigo
                break

    def get_precisa_localizar_usuario(self):
        return self.precisa_localizar_usuario

    def set_precisa_localizar_usuario(self, value):
        self.precisa_localizar_usuario = value


    def get_tipo_localizacao_usuario(self):
        return self.tipo_localizacao_usuario

    def set_tipo_localizacao_usuario(self, value):
        self.tipo_localizacao_usuario = value
