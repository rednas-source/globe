import pyvista as pv

def create_globe(radius=1.0):
    return pv.Sphere(
        radius=radius,
        theta_resolution=180,
        phi_resolution=180,
    )
