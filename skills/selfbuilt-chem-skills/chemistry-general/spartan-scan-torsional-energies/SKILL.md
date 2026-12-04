---
name: spartan-scan-torsional-energies
description: Prepare a DFT geometry and run a constrained PM3 torsional scan in Spartan '26, producing conformer structures and relative-energy tables and plots for a specified molecular torsion.
---

# Constrained torsional profiles in Spartan

Use the graphical workflow below for a specified four-atom torsion in a small organic molecule. It preserves a B3LYP/6-31+G* geometry-preparation step followed by a PM3 energy profile. The output is a model-dependent profile along that coordinate.

## Environment and inputs

Use licensed **Spartan '26 1.1.0 for Windows**. Obtain the installer from the official [version-history/download page](https://www.wavefun.com/spartan-version-history) and follow the individual or network license installation instructions on the [documentation page](https://www.wavefun.com/spartan-documentation). This workflow requires access to Spartan's graphical interface. The [Spartan '26 manual](https://downloads-s3.wavefun.com/support/Spartan26Manual.pdf), especially the torsional-profile tutorial on printed pp.190-191, provides interface illustrations.

Supply these before calculating:

| Input | Required meaning |
| --- | --- |
| Molecular structure | A native .spartan document or supported structure file such as .sdf or .mol2, with intended connectivity and stereochemistry |
| Electronic state | Total charge and number of unpaired electrons; do not infer these solely from import defaults |
| Ordered atoms A-B-C-D | The torsion about B-C; retain this order in measurement and constraint selection |
| Scan definition | Initial/final angles in degrees and number of sampled points |
| Calculation environment | The example uses Ground state in Gas for both stages |

Structure preparation and identification of the intended chemical species are supplied inputs. Geometry optimization below is part of this workflow. Use molecules covered by both selected models; a supported file format alone does not establish model suitability.

## Prepare the DFT geometry

For a concrete adaptable example, start with a supplied **n-butane.sdf**, identify its four carbon atoms in chain order as C1-C2-C3-C4, and use neutral charge and 0 unpaired electrons. These molecule, atom and sampling choices are illustrative; replace them with the supplied case.

1. Choose **File > Open** and open the structure. Confirm connectivity and stereochemistry, then use **File > Save As** to preserve a working native document, for example **butane-dft.spartan**.
2. Choose **Setup > Calculations**. Set **Calculate: Equilibrium Geometry**, **Ground state**, **in Gas**, and **Density Functional / B3LYP / 6-31+G***. Use **More** in the model or basis menus when needed. Select B3LYP itself, rather than a dispersion-corrected variant or an estimated model.
3. Set **Total Charge** and **Unpaired Electrons** from the supplied species. For this unconstrained preparation, leave **Constraints** and **Frozen Atoms** unchecked.
4. Click **Submit**. After successful completion, save the optimized native document. Use **Display > Output** to inspect completed calculation output; executing or queued jobs are inspected through **Options > Monitor**.

The optimized coordinates are the handoff to the next stage. Do not replace them with a newly built structure or silently minimize them with another model.

## Scan the selected torsion

1. With the optimized molecule active, use **File > Save As** to create **butane-pm3-scan.spartan**. This copy separates the optimized starting geometry from the scan setup.
2. Choose **Geometry > Constrain Dihedral**, and select C1, C2, C3, C4 in that order. Click the constraint lock control beside the angle readout to enable it, then check **Profile**.
3. Enter the example range **-180 to +180 degrees**, with **Steps = 37**. Finish the geometry command. In this one-torsion workflow, retain only the intended active torsional constraint.
4. Choose **Setup > Calculations** and set **Calculate: Energy Profile**, **Ground state in Gas**, **Semi-Empirical / PM3**. Enable **Constraints** under **Subject to** and leave **Frozen Atoms** unchecked. Submit from the optimized geometry in this document.
5. When Spartan reports that an auxiliary profile document has been created, choose **Open**. The torsion tutorial names such a result **name.Prof.M0001**. Preserve the returned document containing the calculated conformers.

**Steps counts points, including both endpoints**, rather than intervals:

`spacing = (final angle - initial angle) / (Steps - 1)`

Thus 37 points from -180 to +180 give 10-degree spacing. A 36-point scan over the same endpoints has a different spacing. The endpoints describe the same periodic torsional orientation; do not count them as distinct conformational states.

This is a constrained geometry profile: the specified torsion is constrained while the other unfrozen coordinates can relax. A starting structure far from the first constraint can cause optimization difficulties. Inspect unsuccessful points through the calculation output before treating a partial profile as complete.

## Read, plot and retain the result

Work in the **returned profile document**, rather than the single-molecule setup document.

1. Choose **Display > Spreadsheet**. Select the row label of the conformer that will define zero relative energy, for example the first scan point. Click an empty column header, then **Add > Molecule List > Delta E (kJ/mol)** (shown with a delta symbol in the interface). These values are relative to the selected molecule; record its row identity and angle.
2. Post the scanned coordinate to the spreadsheet: choose **Geometry > Constrain Dihedral**, click the constraint marker, and use the **Post** control beside the angle readout. This creates the constraint column, normally **Constraint (Con1)**. Exit the geometry command.
3. Choose **Display > Plots**, open **Add Plots**, set **X Axis: Constraint (Con1)** and **Y: Delta E (kJ/mol)**, and click **Create**. Inspect the sampled points alongside their conformer structures; a fitted or connecting curve adds no calculated samples.
4. Save the profile document with **File > Save**. Select the angle and relative-energy spreadsheet cells, choose **Edit > Copy**, and paste them into an external spreadsheet for saving as a table. Retain row identifiers, units, reference conformer, atom order, range, point count and calculation settings with that table.

Keep the DFT document, scan setup document and returned profile document: they respectively preserve the initial optimized geometry, scan specification and calculated structures/results.

Use low regions of the profile to inspect candidate conformations within the sampled coordinate and chosen model. Compare relative energies only within a consistently calculated profile; do not subtract PM3 energies from B3LYP energies. Missing energies or fewer successful conformers than requested indicate an incomplete result, not an absence of conformational preference.

PM3 is not reliable for quantitative conformer-energy differences in flexible molecules. This profile alone does not establish global conformer coverage, Boltzmann populations, NOE intensities, a transition state or a reaction mechanism.
