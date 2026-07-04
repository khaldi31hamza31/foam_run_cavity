# scripts/

- `plot_ghia_comparison.py` — genere fig1 (profil Ux vertical) et fig2 (profil Uy horizontal), compares aux donnees de Ghia et al. (1982). Autonome (donnees incluses dans le script).
- `plot_flow_field.py` — genere fig3 (magnitude + streamlines) et fig4 (lignes de courant) a partir de la vraie sortie OpenFOAM (`foamToVTK`). Necessite un cas OpenFOAM reel en entree (voir docstring du script).

Dependances : voir `requirements.txt`.
