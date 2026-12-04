# Density topology and bond-critical-point properties

Use this route for critical points of **electron density**, not ELF or its Laplacian. Work from the input and EDF checks in SKILL.md. The procedure follows manual §4.2.1, pp. 459–465, and the search controls in §3.14.2.

## Normal interactive path

1. Load the original wavefunction. Enter main function `2` (topology); confirm electron density is the function being analyzed.
2. Enter `2` to search with nuclei as initial guesses, then `3` to search from atomic-pair midpoints. These commonly find nuclear and bond CPs respectively; neither guarantees completeness.
3. Enter `0` to list/view located CPs. Record the counts of nuclear `(3,-3)`, bond `(3,-1)`, ring `(3,+1)` and cage `(3,+3)` CPs. For an isolated molecular system, check `nNCP - nBCP + nRCP - nCCP = 1`. Satisfaction is necessary for a complete set but does not prove completeness.
4. Leave the viewer using RETURN and choose `8` to generate topology paths. Choose `0` again. The console now identifies atoms connected to each BCP. Match the target pair using these endpoints and the loaded atom identities; a nearby point alone is insufficient. CP indices are separate from atom indices and may change after another search.
5. Leave the viewer, choose `7`, and supply the identified **CP index**. Save the printed position, type and requested real-space properties. For example, obtain density, Laplacian, ELF and LOL for the BCP joining the supplied Au and hydride indices. Do not copy a CP number from a tutorial.

The normal output is a CP/property block in the console. Retain the endpoint listing with it so the result can be assigned back to the requested bond. GUI maps can supplement this record; the noGUI build cannot provide them.

## When a target BCP is missing

First check atom mapping, input content and EDF handling. Without core density at ECP atoms, artificial CPs and disconnected paths can appear near nuclei. Do not interpret those as a chemically unusual all-electron topology.

If the target remains missing, use the documented search controls rather than reporting an absent bond from the first pass:

- Search options `2`–`5` provide different starting guesses. Option `6`, suboption `-1`, performs an expensive search with starting points around each atom (default 1000 per atomic sphere).
- For missing BCPs, topology option `-1` allows setting the step-size scale factor to `0.5` before retrying.
- Very heavy-atom nuclear CPs may require temporarily loosening gradient-norm/displacement criteria under `-1` for the nuclear search, then **restoring** them before further analysis. The documented alternative is `-4` / `3` to add NCPs at nuclear positions; record manual additions.

Keep the searches and parameter changes with the result. If the requested BCP remains unresolved, report that outcome and omit CP-derived values for that pair. Never use a different CP as its replacement. A Poincaré–Hopf mismatch signals incomplete or otherwise problematic topology; a matching count does not override a missing target path.

## Interpret the properties

A BCP has rank/signature `(3,-1)`: two negative and one positive density-Hessian eigenvalues. The **Laplacian** is the trace (sum) of the Hessian, not an individual eigenvalue. Copy the output labelled `Laplacian of electron density` when reporting ∇²ρ; label any individual eigenvalues separately. Keep `laplfac=1.0` in `settings.ini` for the unscaled Multiwfn Laplacian; a different value multiplies the reported quantity (manual §2.6, function 3). Negative ∇²ρ indicates local density concentration and positive ∇²ρ local depletion. Interpret these with the other properties and the chemical context rather than applying a universal bond-type threshold.

Density has units e/bohr³ and its Laplacian e/bohr⁵ in atomic-unit output. ELF and LOL are dimensionless local descriptors; neither is DI or a bond order. For ECP input, keep their orbital-density limitation from SKILL.md attached to any interpretation. Do not apply hydrogen-bond energy fits from unrelated examples to a metal–hydride bond.