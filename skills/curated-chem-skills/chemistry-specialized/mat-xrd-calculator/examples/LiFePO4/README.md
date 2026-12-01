# LiFePO4 XRD Example

This example demonstrates how to calculate the XRD pattern for LiFePO4 (Olivine structure).

## Files

- [LiFePO4.cif](LiFePO4.cif): The crystal structure of LiFePO4 obtained from Materials Project.
- `LiFePO4_xrd.json`: Calculated diffraction data.
- `https://github.com/learningmatter-mit/AtomisticSkills/blob/0aee5ec716616344a5420af74a6c43cf92fdc9ce/skills/mat-xrd-calculator/examples/LiFePO4/LiFePO4_PV_xrd.png`: Plot of the XRD spectrum.

## How to run

To reproduce the results, run the following command from the project root:

```bash
scripts/_vendor/venv/run cpu python scripts/calculate_xrd.py examples/LiFePO4/LiFePO4.cif --output_dir examples/LiFePO4/
```

## Results

The calculated XRD pattern shows the characteristic peaks for the Pnma space group of LiFePO4.

![LiFePO4 XRD Pattern](https://github.com/learningmatter-mit/AtomisticSkills/blob/0aee5ec716616344a5420af74a6c43cf92fdc9ce/skills/mat-xrd-calculator/examples/LiFePO4/LiFePO4_PV_xrd.png)
