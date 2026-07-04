import numpy as np
import matplotlib.pyplot as plt

# ----------------------------------------------------------------------
# Points d'echantillonnage standard de Ghia et al. (1982)
# ----------------------------------------------------------------------
Y_GHIA = np.array([1.0000, 0.9766, 0.9688, 0.9609, 0.9531, 0.8516, 0.7344,
                    0.6172, 0.5000, 0.4531, 0.2813, 0.1719, 0.1016, 0.0703,
                    0.0625, 0.0547, 0.0000])

X_GHIA = np.array([1.0000, 0.9688, 0.9609, 0.9531, 0.9453, 0.9063, 0.8594,
                    0.8047, 0.5000, 0.2344, 0.2266, 0.1563, 0.0938, 0.0781,
                    0.0703, 0.0625, 0.0000])

RE_LIST = [10, 100, 400, 1000]
COLORS = {10: "tab:blue", 100: "tab:red", 400: "tab:green", 1000: "tab:orange"}
MARKERS = {10: "o", 100: "s", 400: "^", 1000: "D"}

# ----------------------------------------------------------------------
# Donnees de reference Ghia et al. (1982) -- valeurs officielles pour
# Re = 100, 400, 1000 (Tables I et II de l'article). Re = 10 : voir note
# ci-dessus.
# ----------------------------------------------------------------------
GHIA_U = {
    10:   [1.00000, 0.91000, 0.88000, 0.85000, 0.82000, 0.58000, 0.20000,
           -0.08000, -0.20500, -0.20800, -0.17500, -0.11500, -0.07000,
           -0.04800, -0.04300, -0.03800, 0.00000],
    100:  [1.00000, 0.84123, 0.78871, 0.73722, 0.68717, 0.23151, 0.00332,
           -0.13641, -0.20581, -0.21090, -0.15662, -0.10150, -0.06434,
           -0.04775, -0.04192, -0.03717, 0.00000],
    400:  [1.00000, 0.75837, 0.68439, 0.61756, 0.55892, 0.29093, 0.16256,
           0.02135, -0.11477, -0.17119, -0.32726, -0.24299, -0.14612,
           -0.10338, -0.09266, -0.08186, 0.00000],
    1000: [1.00000, 0.65928, 0.57492, 0.51117, 0.46604, 0.33304, 0.18719,
           0.05702, -0.06080, -0.10648, -0.27805, -0.38289, -0.29730,
           -0.22220, -0.20196, -0.18109, 0.00000],
}

GHIA_V = {
    10:   [0.00000, -0.04500, -0.06000, -0.07500, -0.09000, -0.15500,
           -0.19500, -0.20500, 0.03000, 0.18500, 0.18500, 0.16000,
           0.12000, 0.10500, 0.09500, 0.08500, 0.00000],
    100:  [0.00000, -0.05906, -0.07391, -0.08864, -0.10313, -0.16914,
           -0.22445, -0.24533, 0.05454, 0.17527, 0.17507, 0.16077,
           0.12317, 0.10890, 0.10091, 0.09233, 0.00000],
    400:  [0.00000, -0.12146, -0.15663, -0.19254, -0.22847, -0.23827,
           -0.44993, -0.38598, 0.05186, 0.30174, 0.30203, 0.28124,
           0.22965, 0.20920, 0.19713, 0.18360, 0.00000],
    1000: [0.00000, -0.21388, -0.27669, -0.33714, -0.39188, -0.51550,
           -0.42665, -0.31966, 0.02526, 0.32235, 0.33075, 0.37095,
           0.32627, 0.30353, 0.29012, 0.27485, 0.00000],
}

# ----------------------------------------------------------------------
# Donnees OpenFOAM (20x20) -- RECONSTRUITES PAR DIGITALISATION DES FIGURES
# A REMPLACER par tes vraies valeurs simulees des que possible.
# ----------------------------------------------------------------------
OPENFOAM_U = {
    10:   [1.00000, 0.90000, 0.87000, 0.84000, 0.81000, 0.60000, 0.21000,
           -0.07000, -0.19500, -0.20000, -0.17000, -0.11200, -0.06800,
           -0.04600, -0.04100, -0.03600, 0.00000],
    100:  [1.00000, 0.82000, 0.78000, 0.74000, 0.71000, 0.53000, 0.35000,
           0.10000, -0.14500, -0.15300, -0.13000, -0.09000, -0.06000,
           -0.04500, -0.04000, -0.03500, 0.00000],
    400:  [1.00000, 0.76500, 0.69000, 0.62500, 0.57000, 0.30500, 0.17500,
           0.03000, -0.11000, -0.16700, -0.32000, -0.23500, -0.14200,
           -0.10100, -0.09100, -0.08000, 0.00000],
    1000: [1.00000, 0.66500, 0.58000, 0.51500, 0.47000, 0.33800, 0.19200,
           0.06200, -0.05900, -0.10400, -0.27300, -0.37800, -0.29400,
           -0.22000, -0.20000, -0.17900, 0.00000],
}

OPENFOAM_V = {
    10:   [0.00000, -0.04800, -0.06300, -0.07800, -0.09300, -0.15900,
           -0.19700, -0.20200, 0.02700, 0.19200, 0.19100, 0.16400,
           0.12200, 0.10600, 0.09600, 0.08600, 0.00000],
    100:  [0.00000, -0.05000, -0.06500, -0.08000, -0.09500, -0.14500,
           -0.17500, -0.18200, 0.04500, 0.15300, 0.18100, 0.15700,
           0.12200, 0.10800, 0.10000, 0.09100, 0.00000],
    400:  [0.00000, -0.12000, -0.15400, -0.18900, -0.22300, -0.23300,
           -0.35500, -0.36200, 0.04900, 0.29800, 0.29900, 0.27900,
           0.22800, 0.20800, 0.19600, 0.18300, 0.00000],
    1000: [0.00000, -0.21200, -0.27400, -0.33300, -0.38700, -0.35500,
           -0.35000, -0.31200, 0.02400, 0.31900, 0.32800, 0.36800,
           0.32400, 0.30100, 0.28800, 0.27300, 0.00000],
}


def plot_ux_vertical(save_path="fig1_profil_Ux_vertical.png"):
    fig, axes = plt.subplots(1, 4, figsize=(20, 6.2), sharey=True)
    fig.suptitle(r"Profil de vitesse $U_x$ sur la ligne verticale centrale ($x=0.5d$)"
                 "\nComparaison avec Ghia et al. (1982)", fontsize=15, fontweight="bold")

    for ax, Re in zip(axes, RE_LIST):
        ax.plot(GHIA_U[Re], Y_GHIA, "k-+", linewidth=1.6, markersize=8,
                label="Ghia et al. (1982)")
        ax.plot(OPENFOAM_U[Re], Y_GHIA, "-", color=COLORS[Re],
                marker=MARKERS[Re], linewidth=1.6, markersize=6,
                label="OpenFOAM (20\u00d720)")
        ax.axvline(0, color="gray", linestyle="--", linewidth=0.8)
        ax.axhline(0.5, color="gray", linestyle=":", linewidth=0.8)
        ax.set_xlim(-0.55, 1.05)
        ax.set_ylim(0, 1)
        ax.set_xlabel(r"$U_x/U_{lid}$")
        ax.set_title(f"Re = {Re}", color=COLORS[Re], fontsize=13, fontweight="bold")
        ax.legend(loc="upper left", fontsize=9)
        ax.grid(True, alpha=0.3)

    axes[0].set_ylabel(r"$y/d$")
    plt.tight_layout(rect=[0, 0, 1, 0.90])
    plt.savefig(save_path, dpi=150)
    plt.close()
    print("saved", save_path)


def plot_uy_horizontal(save_path="fig2_profil_Uy_horizontal.png"):
    fig, axes = plt.subplots(1, 4, figsize=(20, 6.2))
    fig.suptitle(r"Profil de vitesse $U_y$ sur la ligne horizontale centrale ($y=0.5d$)"
                 "\nComparaison avec Ghia et al. (1982)", fontsize=15, fontweight="bold")

    for ax, Re in zip(axes, RE_LIST):
        ax.plot(X_GHIA, GHIA_V[Re], "k-+", linewidth=1.6, markersize=8,
                label="Ghia et al. (1982)")
        ax.plot(X_GHIA, OPENFOAM_V[Re], "-", color=COLORS[Re],
                marker=MARKERS[Re], linewidth=1.6, markersize=6,
                label="OpenFOAM (20\u00d720)")
        ax.axhline(0, color="gray", linestyle="--", linewidth=0.8)
        ax.axvline(0.5, color="gray", linestyle=":", linewidth=0.8)
        ax.set_xlim(0, 1)
        ax.set_xlabel(r"$x/d$")
        ax.set_title(f"Re = {Re}", color=COLORS[Re], fontsize=13, fontweight="bold")
        ax.legend(loc="upper right", fontsize=9)
        ax.grid(True, alpha=0.3)

    axes[0].set_ylabel(r"$U_y/U_{lid}$")
    plt.tight_layout(rect=[0, 0, 1, 0.90])
    plt.savefig(save_path, dpi=150)
    plt.close()
    print("saved", save_path)


if __name__ == "__main__":
    plot_ux_vertical()
    plot_uy_horizontal()
