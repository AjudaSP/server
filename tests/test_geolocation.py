import geopandas as gpd
import pytest
from shapely.geometry import box

from app.models.APIs.geolocation_service import GeolocationService, get_geolocation_service

SAO_PAULO = {"cidade": "São Paulo", "estado": "SP"}


def shapefile(tmp_path, crs=None):
    municipios = gpd.GeoDataFrame({"NM_MUN": ["São Paulo"], "SIGLA_UF": ["SP"]}, geometry=[box(-47, -24, -46, -23)])
    if crs:
        municipios = municipios.set_crs("EPSG:4326").to_crs(crs)
    arquivo = str(tmp_path / "municipios.shp")
    municipios.to_file(arquivo)
    return arquivo


def test_localizar_cidade(tmp_path):
    servico = GeolocationService(shapefile(tmp_path, "EPSG:3857"))  # reprojeta para WGS84
    assert servico.localizar_cidade_por_lat_lon(-23.55, -46.63) == SAO_PAULO
    assert servico.localizar_cidade_por_lat_lon(0, 0) is None


@pytest.mark.filterwarnings("ignore:'crs' was not provided")
def test_sem_crs(tmp_path):
    with pytest.raises(ValueError):
        GeolocationService(shapefile(tmp_path))


def test_servico_unico_carregado_das_configuracoes():
    servico = get_geolocation_service()
    assert servico is get_geolocation_service()
    assert servico.localizar_cidade_por_lat_lon(-23.55, -46.63) == SAO_PAULO  # tests/municipios.geojson
