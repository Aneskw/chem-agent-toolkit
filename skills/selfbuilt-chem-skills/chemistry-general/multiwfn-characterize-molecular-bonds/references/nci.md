# NCI: wavefunction-based RDG and interaction-region grids

Read this route for the spatial distribution of weak interactions and RDG scatter data. After loading the same prepared wavefunction as any QTAIM analysis, enter **20** (visual study of weak interaction), then **1** (NCI). Do not select the promolecular route: that replaces the supplied wavefunction density.

## Define a region that answers the question

For a normal small/medium molecule, choose **3**, the high-quality whole-system grid, at the grid-definition menu. It covers the molecular bounding box plus extension; record the actual bounds and spacings reported. The preset has approximately 1,728,000 points, rather than a fixed physical spacing. It does not guarantee a sufficiently fine grid for a large system.

Select a different grid when the question requires it:

| Grid-menu response | Use and subsequent inputs |
|---|---|
| -10 | Change extension beyond the molecular boundary, in bohr; then select the grid mode. Retain a buffer if boundary features matter. |
| 4 | Enter point counts or grid spacings for X/Y/Z while covering the whole system; follow the prompt's requested units. Useful when a preset is too coarse. |
| 7 | Center a local box on the midpoint of two supplied atom indices; next enter X/Y/Z point counts and extension distances from the center in bohr. |
| 8 | Reuse the origin, counts and spacings from an existing cube when an exactly matched grid is needed. |

For example, for a local region enclosing the interaction between atoms 1 and 14, the manual's example grid responses are:
```text
7
1,14
40,40,40
3,3,3
```
This defines a box centered at their midpoint, extending 3 bohr to either side along each axis. These are replaceable example values, not a universal resolution or interaction cutoff. A local box excludes other interactions and may omit part of an extended feature. For a whole-system result, use the whole-system route rather than describing this local result as complete.

Record **RDG_maxrho** from settings.ini. By default, where rho >= 0.05 a.u., Multiwfn replaces RDG with 100 to suppress dense chemical-bond regions. Setting RDG_maxrho to 0 disables this screening. Keep the default for a normal weak-interaction analysis; change it only for the intended density range, and report the change. Screening affects which features can appear.

## Inspect and export

After grid calculation, the NCI post-processing menu supplies:

| Response | Result |
|---|---|
| -1 | Display scatter plot, X = sign(lambda2)rho, Y = RDG |
| 1 | Save the scatter graph as an image, following prompts |
| 2 | Write scatter points to output.txt in the current directory |
| 3 | Write sign(lambda2)rho to func1.cub and RDG to func2.cub in the current directory |

Close the scatter viewer to return to the post-processing menu before exporting. Keep both cubes from the same calculation together; do not swap their identities or combine cubes from differing coordinate frames/grids. Retain output.txt as the numerical scatter handoff and use its labels/order as exported. A scatter point corresponds to a grid point, but the scatter alone does not locate that point in molecular space: use the cubes and original atom coordinates for spatial assignment.

The cube pair is the spatial result: sign(lambda2)rho in density units, RDG dimensionless. It can be handed to a molecular grid viewer as an RDG isosurface colored by sign(lambda2)rho. Multiwfn's manual section 3.23.1 documents external color-filled rendering; combined publication rendering is not required for the numerical/grid result here.

For comparisons, keep physical coverage, spacing, density screening and any later isovalue/color scale consistent. Improve spacing for jagged or hole-filled surfaces, enlarge a box that truncates a feature, and recalculate before interpreting apparent absence. Check that the selected atom/region coordinates lie inside the reported grid. Report local coverage explicitly.

## Interpret the density features

Low RDG at low density identifies regions of interest. Within those regions:

- Negative sign(lambda2)rho indicates attractive character; more negative features have greater density.
- Near-zero values are characteristic of low-density, weak van der Waals regions.
- Positive values indicate steric/repulsive character.

lambda2 is the middle eigenvalue of the density Hessian. These signs are descriptors of the density distribution, not interaction energies. A color assignment is meaningful only with its actual scale: the usual negative-blue/near-zero-green/positive-red scheme is a plotting convention. RDG = 0.5 is a common illustrative isovalue and RDG is dimensionless. An omitted feature may reflect grid resolution, box coverage or density screening.

When also using QTAIM, match regions to the path-connected atom pairs and BCP coordinates from that identical wavefunction. A scatter spike approaching RDG = 0 can correspond to a CP, but do not obtain exact CP coordinates/properties by reading a sampled spike. The manual's combined example includes a weak H–H region with no BCP or path. Preserve such a result instead of forcing every NCI region into a QTAIM bond assignment.