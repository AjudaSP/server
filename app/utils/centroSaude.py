import app.models.centroSaude as cs
import app.models.ponto as ponto

def centros_mais_proximos(centros, ponto_referencia, n=5):
    """
    Retorna os n centros de saúde mais próximos de um ponto de referência.
    
    :param centros: Lista de objetos CentroSaude
    :param ponto_referencia: Objeto Ponto que representa a localização de referência
    :param n: Número de centros de saúde a retornar
    :return: Lista dos n centros de saúde mais próximos
    """
    # Calcula a distância de cada centro de saúde ao ponto de referência
    centros_com_distancia = []
    for centro in centros:
        distancia = centro.posicao.distancia(ponto_referencia)
        centros_com_distancia.append((centro, distancia))
    
    # Ordena os centros pela distância
    centros_com_distancia.sort(key=lambda x: x[1])
    
    # Retorna os n primeiros centros
    return [centro for centro, _ in centros_com_distancia[:n]]