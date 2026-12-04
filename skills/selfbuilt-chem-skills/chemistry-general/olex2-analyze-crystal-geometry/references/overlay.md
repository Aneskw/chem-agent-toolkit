# Fragment comparison

Read this for comparisons within one model or between two models. Start with the primary model loaded as described in SKILL.md; retain it as the working model.

## Choose correspondence and load the comparison

For two fragments already displayed in one structure, go directly to matching. For a second structure, use **Tools > Overlay > Overlay Structure** and choose its model file. It appears beside the primary model and automatically enters interactive Match mode. This is a temporary comparison model: **Remove Overlay** removes it. Opening the second file with ordinary File > Open would replace the working model rather than establish this overlay.

Before matching, remove residual Q-peaks from the analysis copy (`kill $Q`), as recommended by the geometry guide. Identify the actual fragments and atom types. Choose automatic matching for fragments with the same connectivity; choose explicit correspondence when disorder, changed element identities, high symmetry or a specific subfragment makes that mapping unsuitable. Do not alter chemical atom types just to force an automatic match.

## Automatic fit

If loading a second model entered Match mode, press Esc before automatic matching. Click **Match All Fragments** or type:

```text
match
```

Olex2 overlays identical displayed fragments and prints RMS deviations **with and without inversion** on the graphics screen. Record both values with their labels, the fragment identities and displayed units. Inspect which fragments were actually matched: a failure to match is not evidence of molecular dissimilarity. Disorder and high symmetry can defeat automatic graph matching; hiding hydrogens with Ctrl+H can help in high-symmetry cases, or use explicit correspondence.

Use this route when a numerical automatic-matching RMS result is requested and the returned correspondence is appropriate. Do not assign that RMS to a different manually selected atom subset.

## Explicit correspondence

For a controlled three-atom fit, first exit interactive Match mode with Esc and clear selection with `sel -u`. Select **three atoms in the first fragment followed by three in the second**, in matching order: A, B, C, then X, Y, Z gives A-to-X, B-to-Y, C-to-Z. Use corresponding, well-separated non-collinear atoms that define the region of interest. Click **Match Selected Atoms**. This route handles the intended correspondence rather than relying on chemical graph identity.

The separate **Mode Match** interaction uses **alternating pairs**, A then X, B then Y, C then Z, up to three pairs. Overlay Structure initially enters this mode. Pair one superimposes the atoms; pair two rotates to minimize their separation; pair three rotates around the line defined by the first two pairs. Press Esc to exit. Do not apply the six-atom grouped selection order inside this interactive mode.

For example, compare two polymorph models by loading `polymorph_A.cif` as primary, adding `polymorph_B.cif` with Overlay Structure, and using either automatic matching or corresponding ring atoms through one of the explicit routes above. Filenames and ring atoms are replaceable; report the chosen route and correspondence. A three-pair visual alignment is not documented as an all-atom least-squares RMS measurement. Record any numerical output only for the fit it actually describes; do not invent an RMS for the manual fit.

## Record and restore

Capture the primary and comparison paths, fragment identities, correspondence/matching mode, both inversion alternatives where reported, and the graphics-screen RMS labels. Retain the console transcript with `text` and describe localized differences only for the atoms actually compared. No universal RMS acceptance cutoff is supplied by this workflow. The inverted alternative is a geometric comparison; choosing the smaller RMS does not determine absolute configuration.

Click **UnMatch** or type `fuse` to restore unmatched fragments and normal bond display. Use **Remove Overlay** to remove the temporary second structure. These operations restore the working display; do not save the combined view as though it were a newly refined crystallographic model.