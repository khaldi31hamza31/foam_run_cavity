import sys
import numpy as np
import matplotlib.pyplot as plt


def load_field(vtk_path):
    """Lit un fichier VTK OpenFOAM et retourne (X, Y, U, V) sur une grille reguliere."""
    import pyvista as pv
    mesh = pv.read(vtk_path)
    if mesh.n_points == 0 and mesh.n_cells > 0:
        mesh = mesh.cell_data_to_point_data()
    U = mesh.point_data["U"] if "U" in mesh.point_data else mesh.cell_data["U"]
    pts = mesh.points
    x, y = pts[:, 0], pts[:, 1]

    # regrille sur une grille reguliere pour un rendu propre (pcolormesh/streamplot)
    from scipy.interpolate import griddata
    nx, ny = 100, 100
    xi = np.linspace(x.min(), x.max(), nx)
    yi = np.linspace(y.min(), y.max(), ny)
    Xi, Yi = np.meshgrid(xi, yi)
    Ux = griddata((x, y), U[:, 0], (Xi, Yi), method="cubic")
    Uy = griddata((x, y), U[:, 1], (Xi, Yi), method="cubic")
    return Xi, Yi, Ux, Uy


def plot_velocity_magnitude(vtk_path, Re, save_path="velocity_magnitude.png"):
    X, Y, Ux, Uy = load_field(vtk_path)
    speed = np.sqrt(Ux**2 + Uy**2)

    fig, ax = plt.subplots(figsize=(7, 6.5))
    cf = ax.contourf(X, Y, speed, levels=40, cmap="jet")
    ax.streamplot(X, Y, Ux, Uy, color="white", density=1.4, linewidth=0.7, arrowsize=0.8)
    fig.colorbar(cf, ax=ax, label="|U| (m/s)")
    ax.set_xlabel("x (m)")
    ax.set_ylabel("y (m)")
    ax.set_title(f"Magnitude de vitesse |U| \u2014 Re = {Re}")
    ax.set_aspect("equal")
    plt.tight_layout()
    plt.savefig(save_path, dpi=150)
    plt.close()
    print("saved", save_path)


def plot_streamlines(vtk_path, t_label, save_path="lignes_de_courant.png"):
    X, Y, Ux, Uy = load_field(vtk_path)
    speed = np.sqrt(Ux**2 + Uy**2)

    fig, ax = plt.subplots(figsize=(7, 6.5))
    strm = ax.streamplot(X, Y, Ux, Uy, color=speed, cmap="jet", density=1.8, linewidth=1.0)
    fig.colorbar(strm.lines, ax=ax, label="|U| (m/s)")
    ax.set_xlabel("x (m)")
    ax.set_ylabel("y (m)")
    ax.set_title(f"Lignes de courant \u2014 cavity (t={t_label})")
    ax.set_aspect("equal")
    plt.tight_layout()
    plt.savefig(save_path, dpi=150)
    plt.close()
    print("saved", save_path)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    vtk_path = sys.argv[1]
    plot_velocity_magnitude(vtk_path, Re=100, save_path="fig3_magnitude_Re100.png")
    plot_streamlines(vtk_path, t_label="0.5s", save_path="fig4_lignes_de_courant.png")
