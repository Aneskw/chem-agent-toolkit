---
name: multiwfn-estimate-hydrogen-bond-energies
description: Use Multiwfn to identify hydrogen-bond critical points in a prepared wavefunction and estimate contact-specific
  binding energies from electron density with justified neutral or charged regressions.
---

# Estimate hydrogen-bond binding energies from QTAIM density

Use this workflow for identified donor–H/acceptor contacts in a prepared molecular wavefunction. It connects each hydrogen-bond BCP to its atoms before applying the density correlation. Outputs are QTAIM descriptors and empirical contact estimates; they do not give solution reaction free energies or energies from NCI surface colors.

## Prepare the inputs and software

Use **Multiwfn 2026.11.29**, Windows 64-bit full binary package, from the official [download page](http://sobereva.com/multiwfn/download.html). Obtain the [matching manual](http://sobereva.com/multiwfn/misc/Multiwfn_manual_2026.11.29.pdf). Unpack the binary archive intact, retaining its DLLs and settings.ini; no compilation is required. Manual section 2.1.1 describes Windows setup. Set nthreads in settings.ini to the machine's physical CPU core count. This walkthrough uses the graphical CP inspection available in the full package.

Required inputs:

- A prepared .wfn or .fchk file containing the electronic wavefunction for the geometry being analyzed. Geometry calculation and wavefunction export are external preparation. An XYZ or a geometry-only quantum-chemistry output cannot replace this input.
- Intended contacts, each identified by donor, hydrogen and acceptor atom indices in that file. Include geometry/state and electronic method/basis/ECP provenance.
- A justified **neutral** or **charged hydrogen-bond model** for each contact and a reason the correlation applies. This is a scientific input, not inferred from a BCP number or the net charge of an entire metal complex. If classification/applicability is unresolved, extract descriptors and leave the energy unassigned.

For ECP wavefunctions, preserve the default automatic EDF supply from Multiwfn's built-in library; record its use. Electron-density topology includes this core-density contribution (manual section 2.5). Do not silently compare EDF-enabled and EDF-disabled analyses. The density correlation is not established here as universally calibrated for every intramolecular or organometallic contact.

## Find and identify the contact BCPs

Example Windows PowerShell launch; replace both paths with the installed executable and prepared input:

```powershell
Set-Location 'D:\analysis\hbonds'
& 'C:\Tools\Multiwfn_2026.11.29_bin_Win64\Multiwfn.exe' 'D:\analysis\hbonds\complex.fchk' -set 'C:\Tools\Multiwfn_2026.11.29_bin_Win64\settings.ini'
```

Use an existing analysis directory. It is the current working directory for relative paths and any exports. The explicit -set selects the supplied settings file even when the executable is elsewhere. Keep the console output for the analysis record.

In the interactive menus:

1. Select main function **2**, topology analysis. Retain its default function, **electron density**. Changing the analyzed function through -11 clears previous topology results and would change the meaning of the BCPs.
2. Select **2** to search from nuclear positions, then **3** to search from atom-pair midpoints.
3. Select **0** to inspect the CP list and distribution. Record the counts and Poincaré–Hopf result. For an isolated molecule, n(NCP) − n(BCP) + n(RCP) − n(CCP) should equal 1. Failure means CPs are missing; satisfaction alone does not establish completeness.
4. Click **RETURN** in the graphics window, then select **8** to generate topology paths and **0** again to inspect them. The console now gives the two atoms connected to each BCP. Enable **CP labels** in the graphics window if needed.
5. For each supplied donor–H···acceptor contact, select the **(3,-1)** CP whose path connects the intended **H and acceptor**. Distinguish it from the covalent donor–H BCP. Record the connected atom indices, CP index and position. CP indices depend on this search; never copy an example's index.
6. Return from the graphics window to the topology menu. Select **7**, then the selected CP index. Confirm **CP type: (3,-1)**. Copy **Density of all electrons** as rho, in atomic units (electron/bohr³), rather than alpha density, spin density or potential energy density. Preserve the full value for arithmetic; retain the printed Laplacian and other descriptors if requested.

Repeat steps 5–6 for all intended contacts in this wavefunction. Start a fresh Multiwfn instance for another input.

If a target BCP is missing, inspect the contact and search distribution before calculating an energy. Manual sections 3.14.2 and 4.2.1 (pp. 463–464) describe further searches: options 4–5 provide additional starting points; after options 2–5, option **6**, suboption **-1**, searches from many points around atoms. For a missed BCP, the manual also suggests reducing the search step-size scale factor to **0.5** through option **-1** and searching again. Record changes, regenerate paths, and repeat atom identification. If still unresolved, report the contact as **BCP not located** with the attempts made. This is not zero binding energy.

## Select the regression and report results

Apply only the equation justified for that contact. Both use total BCP density in a.u. and return signed BE in kcal/mol:

| Contact model | Equation |
| --- | --- |
| Neutral hydrogen bond | BE ≈ −223.08 × rho + 0.7423 |
| Charged hydrogen bond | BE ≈ −332.34 × rho − 1.0661 |

For example, the manual's neutral N–H···O example prints total density 0.3129478049E-01, i.e. 0.03129478049 a.u. Substitution in the neutral equation gives approximately **−6.2 kcal/mol**. This is a source example, not a predicted result for the supplied input. For a justified charged contact, substitute its own extracted rho in the charged equation through the same workflow.

Report one row per intended contact:

| Input/state | Donor–H···acceptor atom indices | CP index / type / position | rho (a.u.) | Model and justification | Equation | Signed BE (kcal/mol) | Topology status |
| --- | --- | --- | --- | --- | --- | --- | --- |

Identify coordinate units from the console when recording CP positions. Attach or save the console property output, CP/path atom assignments, search settings and software version alongside the table. Keep unresolved contacts visible with no assigned BE.

The sign is part of the regression: a negative value represents favorable binding under this convention; more negative estimates indicate stronger binding within applicable, comparable cases. If reporting a positive strength magnitude, label it separately and retain signed BE. Do not force an unexpected sign to be attractive by taking its absolute value.

These are empirical estimates, not measured dissociation energies or calculated solution free energies. The package supplies no universal error bar. Do not sum contact estimates into a total interaction energy without independent justification. The alternative V(rBCP)/2 model uses a different descriptor and is not this workflow.

For the correlation and its applicability, consult [Emamian et al., J. Comput. Chem. 40, 2868 (2019)](https://doi.org/10.1002/jcc.26068) and manual section 4.2.1. When publishing Multiwfn results, follow the download page's citation requirements and the binary package's “How to cite Multiwfn.pdf”.
