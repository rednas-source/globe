import pyvista as pv

from data import load_countries
from globe import create_globe
from borders import build_country_borders

def main():
    countries = load_countries()

    plotter = pv.Plotter(window_size=(1200, 900))
    plotter.set_background("black")

    globe = create_globe()
    plotter.add_mesh(
        globe,
        color="#0d1b2a",
        smooth_shading=True,
        specular=0.3,
    )

    border_meshes = build_country_borders(countries)

    for mesh in border_meshes:
        plotter.add_mesh(mesh, color="white", line_width=1)

    plotter.enable_terrain_style()
    plotter.add_text(
        "Interactive 3D Globe (GeoPandas Borders)",
        font_size=14,
    )

    plotter.show()

if __name__ == "__main__":
    main()
