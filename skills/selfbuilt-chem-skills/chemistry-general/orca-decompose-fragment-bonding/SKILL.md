---
name: orca-decompose-fragment-bonding
description: Use ORCA ETS-NOCV to decompose interaction energies between two supplied molecular fragments and identify
  orbital-interaction channels, including closed-shell and open-shell fragment states.
---

# Fragment interaction energies and NOCV channels

Use ORCA 6.1.1 with a prepared adduct geometry and a scientifically chosen two-fragment partition. The result describes interaction between those fragments at the supplied geometry and electronic states. It does not include relaxation from separately optimized fragments or establish a unique fragmentation.

## Prepare the calculation

Obtain ORCA 6.1.1 for Linux, macOS or Windows from the [official ORCA forum](https://orcaforum.kofo.mpg.de/) (registration and license agreement required); commercial licensing is handled by [FACCTs](https://www.faccts.de/). Follow the [official installation instructions](https://www.faccts.de/docs/orca/6.1/tutorials/first_steps/install.html). Use `orca` and `orca_plot` from the same installation. The serial path below needs no parallel runtime. Geometry preparation and choosing chemically meaningful fragment states are external inputs, not automatic outputs of EDA.

Supply:

- Cartesian coordinates in angstrom, with a fixed atom order; adduct charge and multiplicity.
- Two disjoint atom sets covering the adduct. `%Frag` uses **zero-based, inclusive** indices; fragment labels are 1 and 2.
- Each fragment's charge and multiplicity, plus spin orientation when open-shell. Fragment charges must sum to the adduct charge. Neutral singlets are defaults, so specify all states explicitly.
- A mean-field method and basis appropriate to the system. Normally use the same method for adduct and fragments. Each atom's basis must match between its fragment and the adduct.

Closed-shell fragments follow the example below. If either fragment or the adduct is open-shell, read [electronic-state choices](references/electronic-states.md) before constructing the input. Do not infer fragment states solely from the adduct's multiplicity.

## Run one integrated EDA calculation

Save this complete illustrative Li+–NH3 input as `bond.inp` in a dedicated working directory. BP86/TZVP and these coordinates are replaceable example choices. Preserve the state, membership and basis relationships when replacing them.

```text
! BP86 TZVP EDA

%EDA
  FRAG1 "BP86 TZVP"
  FRAG2 "BP86 TZVP"
  FRAG1_C 1
  FRAG1_M 1
  FRAG2_C 0
  FRAG2_M 1
end

* xyz 1 1
Li  -0.212072   1.951867   0.003088
N   -0.424027  -0.022414  -0.010889
H   -0.914047  -0.381589  -0.841562
H   -0.958117  -0.388240   0.789150
H    0.468043  -0.535155   0.011083
*

%Frag
  Definition
    1 {0} end
    2 {1:4} end
  end
end
```

From that directory run (resolve `orca` to the installed executable if needed):

```sh
orca bond.inp > bond.out
```

ORCA performs the fragment calculations internally. Do not reconstruct the deprecated workflow of separately calculating fragment wavefunctions for routine NOCV generation. Keep the calculation directory, including `bond.gbw`, `bond.NOCV.gbw` and the density container, for plotting.

For fragment settings that need blocks, replace the corresponding `FRAG1`/`FRAG2` string with `FRAG1_METHODFILE "frag1.method"` / `FRAG2_METHODFILE "frag2.method"`. A method file begins with method keywords **without `!`**, followed by any needed blocks. Keep relative files in the working directory. Apply corresponding solvent or other scientific settings to the adduct and fragments consistently. For deliberately mixed fragment bases, assign the matching adduct bases with `%basis FragBasis 1 "..." FragBasis 2 "..." end`; do not change only the fragment strings.
## Read energies and check the decomposition

First confirm SCF convergence for the adduct and fragments and successful completion; missing EDA/NOCV sections or failed SCF calculations do not yield an interpretable decomposition. In `bond.out`, retain the **Energy Decomposition Analysis** table with its Hartree and kcal/mol columns, and the **NOCV analysis** table(s).

For the mean-field path above, use the printed rows to check:

```text
Bond Energy = Orbital Energy + Electrostatic Energy + Pauli Energy
              + Delta E^0(XC) + Delta Dispersion
```

The printed `Pauli Energy` is the exchange-repulsion contribution before adding `Delta E^0(XC)`; combine these two rows when reporting the full Pauli term in the conceptual ETS decomposition. Include dispersion when enabled. `Bond Energy` here is the instantaneous fragment interaction energy, not a relaxed dissociation energy or free energy.

NOCV eigenvalues are in electrons; `DE_k`, `DT_k`, and `DV_k` are in kcal/mol. `DE_k` is the pair's orbital-interaction contribution, divided into kinetic and potential components. Check the full `Sum_k` against `Orbital Energy`, allowing for printed rounding. For open-shell output, sum **Alpha plus Beta**; either spin table alone is incomplete. Do not use only the few plotted channels for this check.

Assign sigma donation, pi donation or polarization from the spatial deformation densities relative to the molecular geometry, rather than from pair rank alone. Negative energies denote stabilizing contributions. If reporting percentages, declare the denominator: for signed contributions use `100 * DE_k / Orbital Energy`, and retain the residual from all unreported channels. This is a fraction of the orbital term, not of the total interaction energy; avoid percentages when the denominator is near zero or cancellations make them misleading.

## Export and interpret deformation densities

From the unchanged calculation directory, start:

```sh
orca_plot bond.gbw -i
```

Use the **ordinary `bond.gbw`**, which accesses deformation densities, rather than `bond.NOCV.gbw`, which stores the NOCV orbitals.

1. Choose **9, List all available densities**. Locate names such as `bond.NOCV0_0.tmp`. Use the actual listed name, not an assumed density-list index.
2. Choose **1, Enter type of plot**, then **2, (scf) electron density**. Reject the proposed `bond.scfp` total density and enter the selected NOCV density name.
3. Choose **4** to set grid intervals (for example 80; adjust for the required spatial resolution), and **5** to select **7, 3D Gaussian cube**.
4. Choose **11, Generate the plot**. Retain the output filename printed by `orca_plot`, then **12** to exit. Repeat for the channels needed.

The default saved set contains the first five contributions, numbered 0–4. Open-shell calculations save five per spin: `NOCV0` for Alpha and `NOCV1` for Beta. These `.tmp` names identify densities inside the container; do not assume separate files with those names must exist. Missing later densities are not evidence that later orbital contributions vanish.

Inspect both positive and negative isosurfaces in a Gaussian-cube-capable viewer. Negative deformation density means depletion and positive means accumulation; state the viewer's sign-to-color mapping and isovalue. A pair of **orbital** isosurfaces is not the pair's **deformation density**. Record density name, spin, corresponding `DE_k`, grid and isovalue with each plot; colors alone cannot establish charge-flow direction.

Deliver the input and atom/state assignments, full EDA table, NOCV sums, selected-channel table with any residual, and exported cubes/figures. Compare systems only with their fragment-state definitions and computational settings made explicit. Channel labels are interpretations conditional on those choices.
