class ErroDominio(Exception):
    """Exceção base para erros específicos da aplicação."""
    status_code = 400


class CepNaoEncontrado(ErroDominio):
    """A API não foi capaz de encontrar o CEP fornecido."""
    status_code = 404


class NenhumMunicipio(ErroDominio):
    """Nenhum município foi encontrado."""
    status_code = 404


class ArtigoNaoEncontrado(ErroDominio):
    """O artigo solicitado não foi encontrado."""
    status_code = 404


class DiretorioDeArtigosNaoEncontrado(ErroDominio):
    """Não foi possível encontrar o diretório de artigos com o caminho dado."""
    status_code = 404


class DiretorioSemJson(ErroDominio):
    """Não foi encontrado nenhum arquivo JSON no diretório."""
    status_code = 404


class EnderecoNaoEncontrado(ErroDominio):
    """A API não foi capaz de encontrar o endereço fornecido."""
    status_code = 404


class ImpossivelLocalizar(ErroDominio):
    """As informações fornecidas não foram suficientes para localizar o usuário."""
    status_code = 404


class ImpossivelLocalizarCidade(ErroDominio):
    """Não foi possível localizar a cidade do usuário."""
    status_code = 404


class ImpossivelLocalizarCodigoCidade(ErroDominio):
    """As informações fornecidas não foram suficientes para localizar a cidade do usuário."""
    status_code = 404
