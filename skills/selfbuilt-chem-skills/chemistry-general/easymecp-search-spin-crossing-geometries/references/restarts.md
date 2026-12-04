# Continue from coordinates or use split inputs

Use this route after an interrupted/unconverged run or when the single-file parser cannot represent a header, notably ExtraOverlays.

## Continue a previous run

Archive `ReportFile`, `run.log` and other desired top-level diagnostics before relaunching: EasyMECP rewrites `ReportFile` and initializes `ProgFile`. This is a new optimization from coordinates, not restoration of the old inverse Hessian or iteration counter. Existing `JOBS*` folders are preserved.

After ordinary iteration exhaustion, `geom` contains the next proposed structure. Copy it to `restart_geom` before launching. After an error, choose a known usable geometry from the paired inputs or trajectory and save plain Cartesian rows to `restart_geom`. An XYZ frame requires removing its atom-count and comment lines. Keep atom order, charge, multiplicities and model chemistry consistent.

A prior single-file run produces `_header_a`, `_header_b` and `_footer`. From the same calculation directory, use the actual flag names:

```bash
python3.11 /path/to/easymecp.py --a_header _header_a --b_header _header_b --geom restart_geom --footer _footer --gaussian_exe /opt/gaussian/g16/g16 --energy_parser dft --max_steps 100 > continuation.log 2>&1
```

Retain appropriate separate state checkpoints in the working directory, or update their paths in the headers. If a header uses relative includes for basis/ECP data, retain those resources too. When no footer is needed, supply an empty footer file. Apply the main skill's convergence and output checks to the newly created `JOBS*` folder.

Alternatively, copy the original single-file input to `continuation.gjf`, replace only its coordinate section with the chosen rows, and invoke the main `-f` command using that file. Preserve header/footer blank-line boundaries. Avoid writing replacement coordinates into the original input before archiving it.

## Start with split inputs

Prepare these files in the calculation directory:

| File | Contents |
| --- | --- |
| `Input_Header_A` | Gaussian percent directives, route containing Force, blank line, title, blank line, charge and state A multiplicity |
| `Input_Header_B` | Equivalent header with state B multiplicity/title and its own checkpoint |
| `start_geom` | Common Cartesian rows only; angstroms |
| `footer` | Prepared basis/ECP or other required post-geometry sections; empty if unused |

Each header ends immediately after its charge/multiplicity line. All normal Gaussian internal blank-line separators still apply. Each state has concrete values: braces are only for the single-file parser. EasyMECP inserts coordinates and the separating blank lines, converts element symbols to numbers, and appends the footer.

```bash
python3.11 /path/to/easymecp.py --a_header Input_Header_A --b_header Input_Header_B --geom start_geom --footer footer --gaussian_exe /opt/gaussian/g16/g16 --energy_parser dft --max_steps 100 > run.log 2>&1
```

The shared invocation options and result checks are the same as for a single-file run. A config-file entrypoint also exists (`--conf crossing.conf`, with `key: value` lines); inspect generated paths before reuse, particularly its initial geometry. Do not combine `-f` with `--conf`. For this pinned implementation, explicitly supplied CLI flags override values from either file; use separate flag/value tokens as in these commands.
