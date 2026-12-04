# LiFePO4 committee inference

Supply at least three independently trained MACE checkpoints and a structure
file or trajectory. This package runs committee inference; training data and
checkpoints are supplied separately.

From this skill directory:

```bash
bash scripts/_vendor/venv/run mlip python scripts/run_committee_inference.py \
    --structures /path/to/bulk_frames.xyz \
    --models /path/to/seed0.model /path/to/seed1.model /path/to/seed2.model \
    --device cuda --output-dir research/uncertainty_bulk \
    --energy-threshold 5.0 --force-threshold 150.0
```

For a multi-head model, add the appropriate `--head`, such as `omat_pbe`.
Repeat with off-equilibrium frames and a separate output directory. Compare
energy standard deviations (meV/atom), force disagreement (meV/Å), and flagged
structures across the two input sets. Validate flagged frames against DFT
before using uncertainty as a selection criterion.
`uncertainty_summary.json` is the upstream example result.

Reference: [Schran et al., J. Chem. Phys. 153, 104105 (2020)](https://doi.org/10.1063/5.0016004).
