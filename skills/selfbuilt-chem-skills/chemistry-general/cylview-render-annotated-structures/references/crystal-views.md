# Crystallographic views

Read this before annotating a CIF. Load the supplied `.cif` with Open, then inspect whether the displayed asymmetric unit is the intended molecular depiction. The refinement and interpretation of disorder or occupancies must already have been resolved upstream; a display expansion does not refine the model.

In **Display > Appearance > Colours and crystal data**, the CIF panel is available when the file carries anisotropic displacement parameters:

- For a molecule completed by crystallographic symmetry, choose the required operation in **Symmetry**, then press **Expand**. Inspect the generated atoms and connectivity before labeling. **Reset symmetry** returns to the asymmetric unit. Use the operation appropriate to the supplied structure; do not expand simply to make the picture look fuller.
- For displacement ellipsoids, enable **ORTEP view** and select **Probability level**: 30%, 50%, 75%, 90% or 95%. State the chosen level in the caption. Fifty percent is a documented usual convention, not a mandatory value.
- Without a CIF carrying displacement parameters, the panel reads **No CIF loaded** and its controls are disabled. This does not by itself mean a coordinate parse failure. A sphere representation can communicate the available coordinates, but cannot deliver an ellipsoid depiction or this panel's symmetry expansion. If either is required, obtain the appropriate complete CIF upstream rather than inventing displacement parameters or symmetry.

Confirm the intended atoms and symmetry-generated portion before returning to the main workflow's style, annotation and export steps. Record any omitted atoms/fragments and symmetry operation used so the caption identifies the actual depiction. Ellipsoid probability describes the displacement representation; it is not a confidence level for a bond-length label. Keep the original CIF as the model source alongside the rendered image.
