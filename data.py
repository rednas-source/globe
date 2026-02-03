import geopandas as gpd
from pathlib import Path

DATA_DIR = Path(__file__).parent / "data"
COUNTRIES_SHP = DATA_DIR / "ne_110m_admin_0_countries.shp"

def load_countries():
    """
    Load Natural Earth country borders using GeoPandas.
    CRS: EPSG:4326 (lat/lon)
    """
    if not COUNTRIES_SHP.exists():
        raise FileNotFoundError(
            f"Shapefile not found: {COUNTRIES_SHP}\n"
            "Download it from Natural Earth and place it in data/."
        )

    world = gpd.read_file(COUNTRIES_SHP)
    world = world.to_crs(epsg=4326)
    return world
