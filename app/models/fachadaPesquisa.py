from app.models.formParser import FormParser
from app.schemas.form import RespostaForm
from app.models.mediadorPesquisa import MediadorPesquisa

class FachadaPesquisa:

    @staticmethod
    def processar_formulario(resposta_form : RespostaForm):
        config = FormParser.parse(resposta_form)
        mediador = MediadorPesquisa(config)
        return mediador.pesquisar()