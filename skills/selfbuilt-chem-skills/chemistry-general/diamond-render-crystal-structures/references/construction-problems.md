# Construction problems

Read this when picture construction is blank, incomplete or inconsistent with the supplied chemistry.

## Atoms listed but no picture

Check **Tools > Options > Picture Start** for the crystal-structure setting and the File Import Assistant's picture-creation choice. For an overview already imported, use **Picture > Create Proposed Picture**. Check whether the Auto Picture Creator is active in the status bar: a hidden pane can still override the start options.

For a multi-dataset input, Picture Start also limits how many datasets automatically receive picture objects; select the intended dataset rather than treating every empty view as a failed import.

The official FAQ also identifies CIF space-group-symbol parsing as a cause of an empty unit-cell view. Compare the imported symmetry with the supplied refined CIF. Resolve an import discrepancy from authoritative structural information before continuing; changing picture style cannot fix incorrectly read symmetry.

## “0 molecules found” or unexpected growth

The status-bar message **“The structure is probably polymeric. 0 molecules, xxx atoms generated”** means that molecular generation stopped, not that the CIF has no atoms. Diamond recursively completes bonding spheres. Connectivity inferred from mean bond lengths or sums of effective radii can connect units that should be separate.

Check **Build > Connectivity**, then **Build > Molecules > Define Molecules...** against the supplied molecular composition and bonds. Correct only chemically justified settings and regenerate the molecular picture from a blank start. Do not remove real coordination bonds merely to force a finite molecule. If the structure is actually extended, isolated-molecule mode is unsuitable; an automatic overview remains available if that meets the requested result.

In **Get Molecules > Cage...**, active crystal, Cartesian or spherical cages and the maximum recursion depth can terminate growth. Inspect inherited cage settings if an expected finite unit is truncated. Do not present a cage-bounded fragment as a completed molecule or blindly increase recursion to overcome incorrect connectivity. Ctrl+Break interrupts molecular generation.

If the supplied chemical information cannot resolve the connectivity or symmetry, report the specific unresolved unit or bond and withhold a completed-molecule claim.

Sources for controls: [version-5 FAQ](https://www.crystalimpact.com/diamond/v5faq.htm), [Generating Molecules](https://www.crystalimpact.com/download/diamond5/docs/Manual_molecules.htm), and [picture-start options](https://www.crystalimpact.com/download/diamond5/docs/Manual_automatic-vs-manual-picture-creation.htm).
