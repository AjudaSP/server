from app.models.ponto import Ponto

class CentroSaude: 
    def __init__(self, 
                 nome, 
                 endereco, 
                 telefone,
                 cidade,
                 estado,
                 latitude=None,
                 longitude=None):
        self.nome = nome
        self.telefone = telefone

        # Geo
        self.posicao = Ponto(latitude, longitude)
        self.endereco = endereco
        self.cidade = cidade
        self.estado = estado

        # Atendimento
        self.horario_atendimento = None

        # Administração
        self.administracao = None # Estadual, Municipal, Federal
        
    def __str__(self):
        return f"Centro de Saúde: {self.nome}, Endereço: {self.endereco}, Cidade: {self.cidade}, Estado: {self.estado}, Telefone: {self.telefone}"

    def posicao(self):
        return self.posicao