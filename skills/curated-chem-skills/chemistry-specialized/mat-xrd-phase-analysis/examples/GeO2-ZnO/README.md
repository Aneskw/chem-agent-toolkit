# GeO2–ZnO phase search

The bundled `GeO2-ZnO_700C_60min.xrdml` is the experimental pattern.
From this example directory, run the package's DARA search with COD candidates:

```bash
python ../../scripts/phase_search.py --xrd_data GeO2-ZnO_700C_60min.xrdml \
    --chemical_system Ge-O-Zn --database cod --output_dir new_phase_search
```

This requires DARA, BGMN and access to COD (or a configured local database).
To use your own candidate CIFs, replace the chemical-system/database arguments
with `--cif_dir /path/to/cifs`.
The search writes ranked phase combinations, Rwp values and refinement plots.
`phase_analysis_results/results_summary.json` retains the upstream example result.
