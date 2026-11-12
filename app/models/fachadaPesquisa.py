from app.models.formParser import FormParser
from app.schemas.form import RespostaForm

class FachadaPesquisa:

    @staticmethod
    def processar_formulario(resposta_form : RespostaForm):
        config = FormParser.parse(resposta_form)
        return config