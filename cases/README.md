# cases/

4 cas OpenFOAM (icoFoam), un par nombre de Reynolds, structure standard :

```
cavity_ReXXX/
├── 0/
│   ├── U     # paroi mobile Ulid=1 m/s (x), 3 parois fixes (no-slip)
│   └── p
├── constant/
│   └── transportProperties   # nu = d*Ulid/Re, d=0.1 m
├── system/
│   ├── blockMeshDict   # domaine 0.1x0.1 m, maillage 20x20
│   ├── controlDict     # deltaT=0.005 s, endTime=0.5 s
│   ├── fvSchemes
│   └── fvSolution      # PISO, nCorrectors=2, solveur p: GAMG
├── Allrun
└── Allclean
```

Valeurs de nu (m²/s) par cas, dérivées de Re = d·Ulid/ν :

| Re   | nu       |
|------|----------|
| 10   | 0.01     |
| 100  | 0.001    |
| 400  | 0.00025  |
| 1000 | 0.0001   |

Pour lancer un cas : `./cases/cavity_Re1000/Allrun` (ou `blockMesh && icoFoam` depuis le dossier du cas).

