from app.schemas.form import RespostaForm
from app.models.parsing.config_busca import ConfiguracaoBusca
from app.models.settings import FILTROS_POSSIVEIS, FILTROS_PRE_BUSCA_POSSIVEIS, FILTROS_POS_BUSCA_POSSIVEIS
from app.models.localizacaoCidade.cidade import Cidade

class FormParser:

    @staticmethod
    def parse(resposta_form: RespostaForm) -> ConfiguracaoBusca:

        config = ConfiguracaoBusca()

        # tipo_ajuda
        if resposta_form.tipo_ajuda != "emergencial":
            config.set_buscar_CAPS(True)

        # tipo_localizacao_usuario
        config = FormParser.parse_localizacao(resposta_form, config)

        # mesma_cidade
        if resposta_form.abrangencia_busca != "somente_cidade":

            cidades : list[Cidade] = []
            for cidade in resposta_form.cidades_interesse:
                cidades.append(Cidade(
                    cidade=cidade.cidade,
                    estado=cidade.estado,
                    codigo=None
                ))

            config.set_cidades_interesse(cidades)

        # filtros
        config = FormParser.parse_filtros(resposta_form, config)

        return config

    @staticmethod
    def parse_filtros(resposta_form: RespostaForm, config: ConfiguracaoBusca) -> ConfiguracaoBusca:

        if not resposta_form.filtros:
            return config

        filtros_invalidos = set(resposta_form.filtros) - set(FILTROS_POSSIVEIS)
        if filtros_invalidos:
            raise ValueError(
                f"Valor inválido para filtro: {sorted(filtros_invalidos)[0]}"
            )

        # filtros_pre_busca
        filtros_pre_busca = config.get_filtros_pre_busca()

        for filtro in FILTROS_PRE_BUSCA_POSSIVEIS:
            filtros_pre_busca[filtro] = filtro in resposta_form.filtros

        config.set_filtros_pre_busca(filtros_pre_busca)

        # filtros_pos_busca
        filtros_pos_busca = config.get_filtros_pos_busca()

        for filtro in FILTROS_POS_BUSCA_POSSIVEIS:

            if filtro in resposta_form.filtros:
                filtros_pos_busca[filtro] = True

                if (
                    filtro == "estabelecimentos_proximos"
                    and config.get_tipo_localizacao_usuario() != "localizacao_atual"
                ):
                    config.set_precisa_localizar_usuario(True)

        config.set_filtros_pos_busca(filtros_pos_busca)

        return config

    @staticmethod
    def parse_localizacao(resposta_form: RespostaForm, config: ConfiguracaoBusca) -> ConfiguracaoBusca:

        # tipo_localizacao_usuario
        tipo_localizacao_usuario = resposta_form.tipo_localizacao_usuario

        if not tipo_localizacao_usuario:
            raise ValueError("O campo 'tipo_localizacao_usuario' é obrigatório.")

        config.set_tipo_localizacao_usuario(tipo_localizacao_usuario)

        match tipo_localizacao_usuario:

            case "localizacao_atual":

                if (
                    resposta_form.latitude is None
                    or resposta_form.longitude is None
                ):
                    raise ValueError(
                        "Os campos 'latitude' e 'longitude' são obrigatórios "
                        "quando 'tipo_localizacao_usuario' é 'localizacao_atual'."
                    )

                config.set_campos_localizacao_usuario({
                    "latitude": float(resposta_form.latitude),
                    "longitude": float(resposta_form.longitude),
                    "cidade": resposta_form.cidade,
                    "estado": resposta_form.estado
                })

            case "cep":

                if not resposta_form.cep:
                    raise ValueError(
                        "O campo 'cep' é obrigatório quando "
                        "'tipo_localizacao_usuario' é 'cep'."
                    )

                config.set_campos_localizacao_usuario({
                    "cep": resposta_form.cep
                })

            case "cidade":

                if not resposta_form.cidade or not resposta_form.estado:
                    raise ValueError(
                        "Os campos 'cidade' e 'estado' são obrigatórios "
                        "quando 'tipo_localizacao_usuario' é 'cidade'."
                    )

                config.set_campos_localizacao_usuario({
                    "cidade": resposta_form.cidade,
                    "estado": resposta_form.estado
                })

            case "endereco":

                if (
                    not resposta_form.numero
                    or not resposta_form.bairro
                    or not resposta_form.cidade
                    or not resposta_form.estado
                ):
                    raise ValueError(
                        "Os campos 'logradouro', 'numero', 'bairro', "
                        "'cidade' e 'estado' são obrigatórios "
                        "quando 'tipo_localizacao_usuario' é 'endereco'."
                    )

                config.set_campos_localizacao_usuario({
                    "logradouro": resposta_form.logradouro,
                    "numero": resposta_form.numero,
                    "bairro": resposta_form.bairro,
                    "cidade": resposta_form.cidade,
                    "estado": resposta_form.estado
                })

            case _:
                raise ValueError(
                    f"Valor inválido para 'tipo_localizacao_usuario': "
                    f"{tipo_localizacao_usuario}"
                )

        return config