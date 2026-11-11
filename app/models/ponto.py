class Ponto:
    def __init__(self, latitude, longitude):
        self.latitude = latitude
        self.longitude = longitude

    def __repr__(self):
        return f"Ponto(latitude={self.latitude}, longitude={self.longitude})"

    def distancia(self, outro_ponto):
        """
        Calcula a distância entre este ponto e outro ponto usando a fórmula de Haversine.
        Retorna a distância em quilômetros.
        """
        from math import radians, sin, cos, sqrt, atan2

        # Raio da Terra em quilômetros
        R = 6371.0

        lat1 = radians(self.latitude)
        lon1 = radians(self.longitude)
        lat2 = radians(outro_ponto.latitude)
        lon2 = radians(outro_ponto.longitude)

        dlon = lon2 - lon1
        dlat = lat2 - lat1

        a = sin(dlat / 2)**2 + cos(lat1) * cos(lat2) * sin(dlon / 2)**2
        c = 2 * atan2(sqrt(a), sqrt(1 - a))

        distancia = R * c
        return distancia