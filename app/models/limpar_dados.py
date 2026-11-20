class Limpeza:
    @staticmethod
    def limpar(dados,lista_de_informacoes):
        dados_limpos=[]
        for dado in dados:
            dados_limpos.append({i:dado[i] for i in lista_de_informacoes})
        return dados_limpos