---
name: gaussian-export-orbital-cubes
description: Export a spatial LUMO grid with Gaussian formchk and cubegen when a prepared closed-shell checkpoint or formatted checkpoint is supplied for visualization or downstream comparison.
---

# Export a Gaussian LUMO cube

Use Gaussian's standalone utilities to turn the intended closed-shell molecular orbitals into a formatted cube of LUMO amplitudes.

## Prerequisites and input choice

Target **Gaussian 16 Rev. C.02**, with its existing `formchk` and `cubegen` executables available in the shell. Use a binary compatible with the machine and OS in the official [platform table](https://gaussian.com/g16/g16_plat.pdf); the example assumes a configured UNIX/Linux installation. Licensed acquisition is through [Gaussian orders](https://gaussian.com/orders/). Follow the official [UNIX binary setup instructions](https://gaussian.com/g16/g16bin_install.pdf), including the Gaussian shell profile and scratch-directory configuration, or consult [technical support](https://gaussian.com/techsupport/) for the installed platform.

Supply one of:

| Input | Entry route |
| --- | --- |
| Binary Gaussian checkpoint, e.g. `molecule.chk` | Convert with `formchk`, then export. |
| Formatted checkpoint, e.g. `molecule.fchk` | Export directly; do not run `formchk` on it. |

The supplied artifact must contain the intended orbitals from a completed, scientifically appropriate **restricted closed-shell** calculation. Geometry preparation, choice of electronic-structure method/basis/solvent and the calculation itself are external prerequisites. Confirm the artifact's identity and calculation state from its accompanying calculation record; export cannot establish scientific adequacy. Open-shell or unrestricted alpha/beta orbital selection requires a different workflow.

## Export

Work in a writable directory containing the chosen input, or replace the filenames with quoted paths. These filenames are examples; choose distinct output names and preserve the source checkpoint.

For a binary checkpoint, run this conversion and continue only if it succeeds:

```sh
formchk molecule.chk molecule.fchk
```

When exchanging artifacts between different computer types, run `formchk -3 molecule.chk molecule.fchk` on the originating computer and transfer the formatted checkpoint. Do not rely on transferring a platform-specific binary checkpoint. An already supplied suitable formatted checkpoint enters at the next command.

Run the common export command:

```sh
cubegen 0 MO=LUMO molecule.fchk lumo.cube -3 h
```

The explicit arguments matter:

- `0` fills the required processor argument and is equivalent to 1; the manual defines this processor control for electrostatic-potential calculations.
- `MO=LUMO` selects the lowest unoccupied molecular orbital symbolically, avoiding a molecule-specific integer index.
- `molecule.fchk` is the formatted input; `lumo.cube` is the output file in the current directory.
- `-3` selects the automatic medium grid, six points per Bohr. This is an example sampling choice, not a universal convergence criterion.
- `h` retains the header needed to locate and interpret the grid.

For a different resolution, the documented automatic choices include `-2` (three points/Bohr) and `-4` (twelve points/Bohr). Keep the resolution with the delivered result. See the [cubegen manual](https://gaussian.com/cubegen/) for custom extents or a shared grid; equal automatic resolution alone does not guarantee equal grid origins or dimensions across molecules. See [formchk](https://gaussian.com/formchk/) for conversion options.

## Read and hand off the result

After successful utility completion, access `lumo.cube` at its resolved path. If a utility reports an error, or the output is missing or empty, resolve the input/environment problem before handing off a result. A conversion failure blocks the binary-input route; changing the extension is not conversion.

Check that the cube describes the intended atoms and a molecular orbital. Its header contains the origin, grid counts and step vectors, and atomic data. For MO output, the atom count is **negative**: its absolute value is the number of atoms. An additional record after the atom records contains the number of orbitals and their orbital numbers. A cube reader must consume that record before reading the field values. Grid direction 1 runs slowest and direction 3 fastest.

For this regular-grid export, Gaussian documents cube values in atomic units, including geometry in Bohr. The selected property is the signed molecular-orbital amplitude. It is not an electron-density export or an orbital-energy measurement. A successful export alone supplies neither a rendered isosurface nor a selectivity prediction. Numerical field comparison additionally requires compatible molecular orientation, grid geometry and orbital conventions; do not subtract independently generated grids merely because their array sizes agree.

Deliver the cube path together with input identity, Gaussian revision and the export command/grid choice. Retain the original checkpoint and derived formatted checkpoint separately so the grid can be regenerated.
