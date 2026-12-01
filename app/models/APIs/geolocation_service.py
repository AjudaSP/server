
from functools import lru_cache

import geopandas as gpd
from shapely.geometry import Point
from app.models.settings import geolocation_data_file

class GeolocationService:

    def __init__(self, data_file: str):
        
        # Load municipal boundaries once
        self.municipalities = gpd.read_file(data_file)

        # Ensure coordinates use WGS84
        if self.municipalities.crs is None:
            raise ValueError("Municipality dataset has no CRS")

        self.municipalities = self.municipalities.to_crs(
            "EPSG:4326"
        )

        # Build spatial index
        self.spatial_index = self.municipalities.sindex

    def get_city(self, latitude: float, longitude: float):
        point = Point(longitude, latitude)

        # Find only polygons intersecting the point
        candidates = self.spatial_index.query(
            point,
            predicate="intersects"
        )

        if len(candidates) == 0:
            return None

        municipality = self.municipalities.iloc[candidates[0]]

        return {
            "cidade": municipality["NM_MUN"],
            "estado": municipality["SIGLA_UF"]
        }

    def localizar_cidade_por_lat_lon(self, latitude: float, longitude: float):
        return self.get_city(latitude, longitude)

geo = GeolocationService(geolocation_data_file)

@lru_cache
def get_geolocation_service():
    return geo