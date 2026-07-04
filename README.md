# foam_run_pv

Étude numérique de l'écoulement en cavité entraînée (*lid-driven cavity flow*), simulée sous OpenFOAM et comparée aux résultats de référence de Ghia, Ghia & Shin (1982). Dépôt créé dans le cadre de la thèse encadrée par Pr Hanoune, en suivant une structure inspirée de *foam_run_dune*.

## Description du cas

- Solveur : `icoFoam` (OpenFOAM v2506) — écoulement incompressible, laminaire, fluide newtonien isotherme
- Maillage : structuré, 20×20 cellules
- Nombres de Reynolds étudiés : Re = 10, 100, 400, 1000
- Référence de comparaison : Ghia (1982)

## Structure du dépôt

| Dossier     | Contenu |
|-------------|---------|
| `cases/`    | Un sous-dossier par Re, structure standard d'un cas OpenFOAM (`0/`, `constant/`, `system/`) |
| `scripts/`  | Scripts Python de post-traitement (comparaison aux données de Ghia et al.) |
| `figures/`  | Figures de résultats (profils de vitesse comparés à Ghia et al.) |
| `report/`   | Exposé (PDF) |

## Prérequis

- OpenFOAM v2506
- Python 3 (voir `scripts/requirements.txt`)

## Reproduire un cas

```bash
cd cases/cavity_Re1000
blockMesh
icoFoam
python ../../scripts/plot_ghia_comparison.py
```

## Résultats principaux

- **Re = 10** : très bon accord avec Ghia et al. (erreurs < 1 %)
- **Re = 100** : écarts systématiques, attribuables à la résolution grossière du maillage
- **Re = 400 et Re = 1000** : accord étonnamment bon malgré le maillage grossier (20×20)

## Auteur

Hamza khaldi — encadré par Pr Hanoune
