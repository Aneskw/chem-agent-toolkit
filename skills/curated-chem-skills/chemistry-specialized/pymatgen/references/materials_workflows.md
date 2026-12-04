# Materials workflow recipes

These recipes combine structure-first workflows from Deep-Matter-Chem-Skills and SciAgent with the local analysis CLIs. See [source attribution](../SOURCES.md).

## Primitive cell, symmetry and XRD

Diamond Si uses an FCC primitive lattice with a two-atom basis. A cubic lattice with only these two sites represents a different structure.

```python
from pymatgen.core import Lattice, Structure
from pymatgen.symmetry.analyzer import SpacegroupAnalyzer
from pymatgen.analysis.diffraction.xrd import XRDCalculator

a = 5.431  # Angstrom
si = Structure(Lattice([[0, a/2, a/2], [a/2, 0, a/2], [a/2, a/2, 0]]),
               ["Si", "Si"], [[0, 0, 0], [0.25, 0.25, 0.25]])
analyzer = SpacegroupAnalyzer(si, symprec=0.01, angle_tolerance=5)
assert analyzer.get_space_group_number() == 227
assert abs(si.volume - a**3 / 4) < 1e-8
conventional = analyzer.get_conventional_standard_structure()
pattern = XRDCalculator(wavelength="CuKa").get_pattern(si, two_theta_range=(10, 90))
peaks = list(zip(pattern.x.tolist(), pattern.y.tolist(), pattern.hkls))
```

The pattern is a calculated powder pattern from the supplied structure. Retain wavelength, angular range and intensity normalization for comparison with measured diffraction. Standard-cell conversion can change basis and site order.

## Supercell, substitution and surface preparation

```python
from pymatgen.core.surface import SlabGenerator

supercell = si.copy()
supercell.make_supercell([2, 2, 2])
assert len(supercell) == 8 * len(si)
substituted = supercell.copy()
substituted.replace(0, "Ge")

slabs = SlabGenerator(conventional, (1, 1, 1), min_slab_size=12,
                      min_vacuum_size=15, center_slab=True).get_slabs()
assert slabs
```

Keep termination, Miller index, cell transformation and parent-site mapping. Inspect thickness, vacuum and stoichiometry; charged/polar surfaces need an appropriate physical model. A substitution or removed-site structure is a calculation precursor. Defect formation energies additionally require charge-state, chemical-potential and finite-size corrections.

## Local phase diagram

Save this synthetic, total-energy dataset as `entries.json`. Each energy is **eV per listed entry**, rather than eV/atom:

```json
{
  "schema_version": "1.0",
  "energy_unit": "eV",
  "energy_basis": "total_per_entry",
  "provenance": {"source": "synthetic example", "method": "one energy convention"},
  "entries": [
    {"entry_id": "Li", "composition": "Li", "energy_eV": -1.0, "provenance": {"source": "synthetic"}},
    {"entry_id": "O2", "composition": "O2", "energy_eV": -2.0, "provenance": {"source": "synthetic"}},
    {"entry_id": "Li2O", "composition": "Li2O", "energy_eV": -4.0, "provenance": {"source": "synthetic"}}
  ]
}
```

Run `python scripts/phase_diagram_generator.py entries.json --analyze Li2O` from the package directory. Here Li2O has formation energy -1/3 eV/atom and lies on the hull of this supplied entry set. Real screening needs compatible computed entries and competing phases; retain exclusions and correction metadata.

## ASE interchange

```python
from pymatgen.io.ase import AseAtomsAdaptor
from ase.io import write, read

atoms = AseAtomsAdaptor.get_atoms(si)
write("si.extxyz", atoms, format="extxyz")
recovered = AseAtomsAdaptor.get_structure(read("si.extxyz", format="extxyz"))
assert abs(recovered.volume - si.volume) < 1e-8
assert len(recovered) == len(si)
```

Use extxyz with cell/PBC metadata for periodic structures; inspect site properties and oxidation states explicitly when they matter. For matminer features, retain feature labels and failed rows; for Phonopy, retain primitive/supercell transformations and atom mapping. For VASP dataset extraction, keep convergence flags and calculation settings alongside scalar values. See [I/O](io_formats.md) and [transformations](transformations_workflows.md) for the corresponding interfaces.
