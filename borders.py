import numpy as np
import pyvista as pv
from math import sin, cos, radians
from shapely.geometry import Polygon, MultiPolygon

def latlon_to_xyz(lat, lon, radius):
    lat = radians(lat)
    lon = radians(lon)

    return np.array([
        radius * cos(lat) * cos(lon),
        radius * cos(lat) * sin(lon),
        radius * sin(lat),
    ])

def polygon_to_lines(geom, radius):
    meshes = []

    if isinstance(geom, Polygon):
        rings = [geom.exterior.coords]
    elif isinstance(geom, MultiPolygon):
        rings = []
        for poly in geom.geoms:
            rings.append(poly.exterior.coords)
    else:
        return meshes

    for ring in rings:
        points = np.array([
            latlon_to_xyz(lat, lon, radius)
            for lon, lat in ring
        ])

        if len(points) > 1:
            meshes.append(pv.lines_from_points(points))

    return meshes

def build_country_borders(gdf, radius=1.002):
    meshes = []

    for _, row in gdf.iterrows():
        geom = row.geometry
        meshes.extend(polygon_to_lines(geom, radius))

    return meshes
