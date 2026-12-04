# Spin selection and spatial-grid controls

Read this when the input is unrestricted/open-shell, the requested orbital is diffuse, or exported grids need matching spatial sampling. Controls below refer to Multiwfn 2026.11.29; see manual sections 3.2, 3.6, 3.200.3 and 4.0.1.

## Open-shell orbital identity

For unrestricted input the GUI list holds all Na alpha orbitals followed by all Nb beta orbitals. The GUI selection **text box** also accepts negative spin-local indices: `-9` shows beta orbital 9 and selects list entry Na+9. That negative GUI shorthand must not be confused with the positive combined-list index used in the orbital table.

Spin-qualified frontier labels avoid ambiguity in the GUI: `la` means alpha LUMO and `hb-3` means beta HOMO-3. Resolve each against **Orbital info. > Show all** and retain spin, occupation, spin-local index and combined index. Do not apply closed-shell occupation assumptions to open-shell inputs. For restricted open-shell files inspect the actual occupations and featured-orbital information rather than assuming a doubly occupied HOMO.

For exporter `200 > 3`, use the resolved positive indices shown in the full orbital listing, including the beta block offset. Do not pass a negative GUI index as an exporter instruction. The exporter supports HOMO/LUMO-relative selection for restricted and unrestricted single-determinant inputs; the on-screen prompt defines accepted label syntax. Explicit resolved indices keep the export mapping unambiguous. Preserve that mapping alongside cube filenames.

## Diffuse orbitals and grid matching

A smooth but clipped surface is still incomplete. In function 0 choose **Other settings > Set extension distance** before reselecting the orbital. The manual's example for a Rydberg orbital is **12 Bohr**, a starting example rather than a universal requirement. This changes the box extension; the default comes from `Aug3D` in `settings.ini`. Increase isosurface quality as necessary because a larger box at fixed point count has coarser sampling.

The cube exporter asks for its own grid settings. At that prompt:

- **`-10` Set extension distance of grid range** adjusts the box used by automatic grid modes. Set it before selecting a grid quality.
- **`1`, `2`, `3`** select low, medium and high quality with approximately 125000, 512000 and 1728000 points. Actual directional counts adapt to molecular shape; these labels do not ensure equal resolution across species.
- **`4`** allows directional point counts or spacing with an automatically determined range; follow the prompt and its units.
- **`8`** reads origin, counts and spacing from an existing cube. Use this when datasets must share precisely the same spatial grid, with coordinates already in the intended common frame. Grid matching itself does not align molecular geometries.

For a diffuse orbital, enlarge the exporter range as well as the GUI range. Record grid origin, directional counts/spacing and extent reported by the program. Reinspect the exported surface at the intended isovalue; refine sampling or enlarge the range when the displayed character is unresolved or cut off. An image's GUI settings do not establish the cube's grid parameters.
