# Assess absolute structure after refinement

Use this route only for a fully refined **non-centrosymmetric** structure with measured Friedel pairs retained in the reflection data. A chemically chiral drawing or a solved molecular skeleton alone does not supply the required diffraction evidence.

## Obtain the documented estimate

1. Confirm that **SHELXL 2018/3** is the active refinement backend and that the model, cell, wavelength, atom types and reflection file correspond.
2. Retain Friedel opposites during external data preparation. For this small-molecule route, use the normal **MERG 2** treatment rather than MERG 4, which merges Friedel opposites and suppresses anomalous-scattering information.
3. Finish the chemical model and refinement, then inspect the final structure-factor calculation in the current `.lst`. SHELXL automatically estimates the Flack absolute-structure parameter by the **Parsons quotient method** for eligible non-centrosymmetric structures. Locate the line identifying Flack x, its uncertainty and the selected quotients.
4. Preserve the estimate, uncertainty, method and supporting diagnostics with the final CIF/model.

Do not add TWIN/BASF solely to produce a “definitive” Flack value. A TWIN instruction without a matrix, or one with a negative-determinant matrix, disables the Parsons calculation. An existing physically justified twin model must not be removed just to obtain the estimate; resolving that refinement is outside this ordinary-model route.

## Interpret without forcing a hand

| Observation | Supported interpretation/action |
|---|---|
| x compatible with zero and uncertainty small enough to distinguish alternatives | Supports the absolute structure represented by the refined coordinates. |
| x near one with small uncertainty | Indicates that the opposite hand should be considered. Report the inversion warning; correction must account for the space-group setting, then be refined and reassessed. |
| x intermediate between zero and one | Investigate model/symmetry and possible inversion twinning; do not treat it as a direct measurement of solution enantiomeric excess. |
| x near 0.5, even with small uncertainty | Check for missed centrosymmetry before concluding racemic twinning. |
| Missing estimate, absent Friedel pairs, or uncertainty too large to distinguish alternatives | Absolute structure remains unresolved by this analysis. A small R1 does not supply the missing evidence. |

No universal numerical acceptance threshold is supplied here. Interpret the uncertainty and data/model quality together. Anomalous signal depends on the experiment; absence of a heavy atom alone does not prove that the analysis is impossible.

This route assesses the absolute structure of the crystal model. It does not automatically assign molecular CIP descriptors, measure bulk enantiopurity or establish a reaction mechanism.

For calculation conditions and the TWIN interaction, consult [SHELX FAQ Q14–Q16](https://shelx.uni-goettingen.de/faq.php); for the automatically reported estimate, see the [SHELXL guide](https://shelx.uni-goettingen.de/shelxl_user_guide.pdf), AGS4 worked example.
