# Electronic-property panels

Read only the mode required by the supplied data. Load that data file through **Open…**, inspect its geometry and connectivity using the common workflow, and return to the main skill for labels, pose saving and scaled export. Controls below are documented in the [CYLview26 manual](https://www.cylview.org/CYLview26_UserManual.pdf), **Surfaces / Choosing orbitals** (pp.20–21) and **Charges and spin** (p.32).

## Orbital surfaces

### Generate from formatted-checkpoint coefficients

Supply a Gaussian `.fchk` with the basis and MO coefficients for the intended structure and electronic state. Obtaining that file from the calculation is external preparation; a binary `.chk`, XYZ or geometry-only log is not an interchangeable input.

1. Open the `.fchk`. Go to **Add > Surfaces**, set **Surface type > Molecular Orbital** and press **Select orbitals…**.
2. The energy-level diagram initially shows frontier levels, HOMO−4 through LUMO+4. Hover a tick to inspect its orbital number, energy and occupation. Click the requested level, for example **HOMO**; click again to deselect. For a separate comparison panel select **LUMO+2**, not LUMO. The HOMO/LUMO offset is part of the result identity.
3. Restricted files have an MO column. Unrestricted files have separate α and β columns: select and record the required spin channel and orbital. Do not confuse an α-HOMO with a β-HOMO. Finish with **Select** to return the picks; no grid has yet been calculated.
4. Set **Grid resolution** (80–240 voxels per dimension), **Iso-value**, positive/negative lobe colours, transparency and material, then **Generate**. A replaceable starting display is grid resolution **160** and orbital iso-value **0.05** (the documented orbital default), with distinct lobe colours. This is a display example, not a validated scientific threshold. Use a finer grid within the supported range when coarse surface detail affects the figure.
5. Generate creates one surface per selected orbital and clears the successful picks. Only the last surface is initially visible. For a single-orbital panel, use the **Visible** checkboxes in the Surfaces list to show only the intended orbital; do not mistake a hidden earlier surface for a failed calculation.
6. To adjust a surface, select it and press **Edit**; **Generate** becomes **Update**. Moving the iso-value slider redraws from the existing grid, and a typed value applies on Return. A new orbital or grid resolution requires a full grid calculation; **Recalculate MOs** rebuilds it. Leave **OIT** on for overlapping surfaces.

Orbital iso-values use a slider spanning 0.01–0.1; the numeric box accepts values up to 5.0 for core orbitals. If an orbital never reaches the chosen iso-value, **no surface is added**, the status line reports its largest value and the orbital stays picked. Check the intended orbital and status, then lower the display threshold where justified and document it. This absence does not demonstrate that the orbital or electron density is absent.

For example, to compare HOMO and LUMO+2 of one supplied allene `.fchk`, generate both, show HOMO alone, save a pose and export `allene-HOMO.png`; then show LUMO+2 alone, retain orientation, scale and display settings, save another pose and export `allene-LUMOplus2.png`. Inspect each saved image and associate it with its actual orbital number and spin channel.

### Load a precomputed orbital cube

Use **Open…** on an identified orbital `.cube/.cub`. CYLview loads its precomputed grid directly. Review the resulting structure and the surface in **Add > Surfaces**; use its visibility and editing controls to prepare the panel, then perform shared annotation/export. There is no coefficient-based orbital picker or new orbital energy diagram to use for this route, and no need to recompute an MO grid.

Establish orbital identity from the supplied cube provenance, including orbital index/offset and spin channel where relevant. A filename containing “HOMO” is insufficient if its origin is unknown. Surface resolution is limited by the supplied grid; obtain a better prepared cube if it is insufficient. Do not treat **Grid resolution / Recalculate MOs** as a way to recover missing coefficients from a cube. General scalar fields are outside this route.

For either route, record input/state, orbital identity, spin channel where present, iso-value, grid setting or cube provenance, lobe colours, transparency and visible surfaces alongside the export. Comparing apparent localization requires comparable orientation and display settings. Changing the iso-value changes the visible extent; surface size alone is not a quantitative population analysis.

## Atomic-charge panels

Supply a Gaussian `.log/.out` containing the population scheme requested for the intended geometry. Population calculations are external preparation. Opening a geometry-only file or manually labelling guessed values does not fulfill this mode.

1. Open the calculation output and check the intended structure. Go to **Analyze > Properties > Charges and spin**.
2. Choose **Charge type** from the parsed data. The available list depends on the file; it can include Mulliken, NPA, ESP, Hirshfeld, CM5 and APT. Confirm the per-atom table against the expected atoms and the requested scheme. If the scheme is absent or the data cannot be associated with the intended geometry, obtain the correct output rather than silently switching models.
3. Select **Mapping**:

   - **Label** overlays numerical charges on every atom, useful for a quantitative annotated panel.
   - **Color gradient** colours negative atoms red, zero white and positive atoms blue; each half-bond follows its endpoint atom.
   - **Physical (colour + size)** also changes atom diameter with charge amplitude and thins bonds.
   - **None** shows the tables without applying a charge mapping.
4. For example, choose **Mulliken > Label** for a supplied Mulliken analysis and export `allene-Mulliken.png` through the common workflow. For a colour panel, choose **Color gradient**, identify the sign colours and scheme in the caption, then export a separately named image. Physical mapping changes the apparent atom sizes, so use the same mapping mode throughout such comparisons.
5. Preserve the input/state, charge scheme, mapping mode and sign-colour convention with the figure. Read numerical values from the table or labels; no calibrated common numerical colour range is specified by this workflow, so equal saturation across independent figures is not evidence of equal charge.

Mulliken charges depend strongly on the basis set and support qualitative interpretation within the declared calculation context. If the scientific question permits an alternative and it is present, the manual recommends NPA, Hirshfeld or CM5 for greater stability across basis sets. Keep the requested scheme for a scheme-specific comparison. A charge colour map displays a population partition, not an independently measured charge or a new reactivity calculation.
