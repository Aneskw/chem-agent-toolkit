---
name: multiwfn-calculate-fukui-reactivity
description: Calculate Hirshfeld-condensed Fukui indices and real-space Fukui or dual-descriptor cubes with Multiwfn from consistent N, N+1 and N-1 wavefunctions; optionally prepare the three single-point calculations with Gaussian.
---

# Compare molecular reactive sites with finite-difference Fukui analysis

Use Multiwfn main function 22 to compare sites susceptible to nucleophilic or electrophilic attack. Choose atomic indices for an atom-ranked comparison, real-space grids for spatial localization, or both from the same three electronic states.

## Environment and inputs

Use **Multiwfn 2026.11.29**, obtainable from the [official download page](http://sobereva.com/multiwfn/download.html). Unpack the Windows 64-bit binary package, retaining its supporting files. The normal example below uses Windows. The full Linux binary is also supported: follow manual §2.1.2 for Motif/libXm.so.4, executable permission, stack settings and Multiwfnpath. The noGUI build cannot provide direct visualization; use the full build for that route. The [matching manual](http://sobereva.com/multiwfn/misc/Multiwfn_manual_2026.11.29.pdf), §§3.25.2 and 4.22.1, documents this interface. Support is available through the [Multiwfn forum](http://sobereva.com/wfnbbs).

Required preparation:

| Input | Contract |
| --- | --- |
| N-state structure | Scientifically appropriate optimized geometry; XYZ coordinates are in angstroms if using XYZ |
| Three wavefunctions | N.wfn, N+1.wfn, N-1.wfn, including wavefunction and electronic energy; alternatively supply .wfx, .fch or .mwfn at the state-specific prompts |
| Electronic-state specification | Supplied charges and multiplicities for each state; for N-state charge Q, charges are Q, Q-1 and Q+1 respectively |
| Common calculation specification | Same geometry, atom identities/order, coordinate frame, method, basis/ECP and other model settings across the three states |

N is an electron count, not a declaration that the molecule is neutral. Do not relax the charged states: the intended differences measure electronic response at the optimized N-state geometry. Use a model appropriate to the charged states, including adequate basis flexibility for electron addition. Do not infer multiplicities merely from the sign of charge.

If wavefunctions are missing, follow [three-state preparation](references/three-state-preparation.md) before analysis. Geometry optimization and scientifically justified state/model selection are external preparation. Gaussian is needed only for that conditional generation route.

## Shared analysis session

Create a separate writable directory per molecule/calculation set. Put the three wavefunctions there; avoid old files with the same fixed names. Launch Multiwfn from that directory so its automatic lookup and outputs use the intended set.

Illustrative PowerShell command; replace installation and analysis paths:

```powershell
Set-Location 'D:\analysis\molecule-a'
& 'C:\tools\Multiwfn_2026.11.29\Multiwfn.exe' '.\N.wfn'
```

At the main menu enter `22`. If using a structure file instead, load that file at startup; its atomic information must match the wavefunctions. Function 22 automatically seeks the three named .wfn files in the current directory. When a state file is missing, supply its actual path at the corresponding prompt; this also enables the alternative formats above. Keep track of the electron-count role rather than relying on a filename alone.

### Atomic comparison

Select `2 Calculate various quantitative indices`. Multiwfn computes Hirshfeld charges and writes **CDFT.txt** in the current directory. Read its table headed “Hirshfeld charges, condensed Fukui functions and condensed dual descriptors,” using the printed atom numbers and elements to map values to the input structure.

Retain these columns:

| Column | Charge-based convention | Use |
| --- | --- | --- |
| q(N), q(N+1), q(N-1) | Hirshfeld atomic charges, in elementary-charge units | Verify state assignment and population differences |
| f+ | q(N) - q(N+1) | Larger values indicate stronger susceptibility to nucleophilic attack |
| f- | q(N-1) - q(N) | Larger values indicate stronger susceptibility to electrophilic attack |
| f0 | (f+ + f-)/2 | Radical-response indicator |
| CDD | f+ - f- | Condensed dual descriptor |

The manual labels this output block in “e”; preserve its units and population convention in exported tables. Do not interchange charge differences and electron-population differences without reversing the appropriate signs. CDFT.txt also includes other indices; their presence does not make them part of this analysis.

Inspect charge sums against the specified total charges. A material discrepancy indicates unreliable Hirshfeld quadrature; manual §3.9.1 directs increasing radpot and sphpot in settings.ini and recalculating. Do not impose an invented universal numerical tolerance.

### Spatial comparison

From function 22 select `3 Calculate grid data of Fukui function, dual descriptor and related functions`. For an initial map choose `2 Medium-quality grid`, as in the manual example. Multiwfn evaluates the densities of all three states on the grid.

At the resulting postprocessing menu:

1. Keep the grid scale factor at **1** for unscaled Fukui functions and dual descriptor. Scaling by softness or electrophilicity changes the quantity being exported.
2. Use the displayed visualization choices for f+, f-, f0 or the dual descriptor. For the dual descriptor inspect both positive and negative isosurfaces.
3. Use the corresponding cube-export choices to save the desired functions in the current directory. Preserve the filenames reported by Multiwfn and identify each file's descriptor in the result manifest; the manual uses f+.cub and DD.cub for the corresponding exports.

Here f+ = rho(N+1) - rho(N), f- = rho(N) - rho(N-1), f0 = (f+ + f-)/2, and DD = f+ - f-. Unscaled real-space values have density units, electrons/bohr^3. Cube files retain the grid geometry for downstream visualization.

Record grid extent/resolution and chosen isovalues. Isovalue 0.007 a.u. is a manual illustration, not a chemical acceptance threshold. Use consistent display settings for comparisons; refine the grid if a spatial conclusion depends on coarse features. An absent isosurface at a chosen value means the field did not produce that contour, not that the molecule has no reactive sites.

## Interpretation and handoff

Positive DD/CDD favors nucleophilic attack; negative values favor electrophilic attack. Relative values also matter: a more positive site is relatively more favorable for nucleophilic attack, even when comparing sites of the same sign. Atomic indices and spatial lobes describe different representations; isosurface size is not an atom-condensed index.

Deliver CDFT.txt and/or the exported cubes, plus a concise atom/site comparison. Include the state-file mapping, charges/multiplicities, common calculation level, geometry identity, Multiwfn version, Hirshfeld convention and any grid/display settings. Keep source wavefunctions and calculation logs accessible for auditing.

If a file cannot be read, a state calculation failed, or geometry/atom order/model differs between states, repair the inputs before reporting finite-difference descriptors. These descriptors support electronic site comparisons; they do not establish reaction barriers, rates or exhaustive regioselectivity. This workflow uses the three-density finite difference, not a frontier-orbital or spin-density approximation.

When publishing results, follow the download page's citation terms for Multiwfn, including the 2012 J. Comput. Chem. and 2024 J. Chem. Phys. software papers.