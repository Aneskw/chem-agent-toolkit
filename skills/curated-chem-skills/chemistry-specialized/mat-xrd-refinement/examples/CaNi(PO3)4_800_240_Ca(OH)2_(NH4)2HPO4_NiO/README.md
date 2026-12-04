# Multiphase Rietveld Refinement of CaNi(PO3)4 System

This example explores a complex multiphase experimental XRD scan, consisting of a synthesis reaction product containing `CaNi(PO3)4` and other intermediate reagents like `NiO` or byproduct phases at 800°C.

### Files Provided:
- `CaNi(PO3)4_800_240_Ca(OH)2_(NH4)2HPO4_NiO.xy`: The multi-component experimental XRD scan data.
- `cifs/`: Reference structural constraints. Includes target product and remaining precursors.
- `refinement_results/`: Outcome metrics, goodness of fit, and phase ratios resulting from DARA.

### Workflow

This example runs a simultaneous multi-phase Rietveld refinement to quantitatively ascertain the sample's purity and presence of defect pathways.

```bash
python ../../scripts/refine.py \
    --xrd_data "CaNi(PO3)4_800_240_Ca(OH)2_(NH4)2HPO4_NiO.xy" \
    --cifs cifs/*.cif
```

The resulting fraction estimates for each structure are written out, and the full experimental overlay is modeled in `_refinement.png`.


Run from this example directory with DARA and BGMN installed. The script writes its refinement document and `<pattern>_refinement.png` under `refinement_results/` beside the input pattern.
