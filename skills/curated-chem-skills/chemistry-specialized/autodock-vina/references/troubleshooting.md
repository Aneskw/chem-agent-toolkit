# Docking troubleshooting

| Symptom | Check and action |
| --- | --- |
| Tool missing | Run `scripts/dock_batch.py check`; confirm the selected Python environment and executable PATH. The Python bindings and CLI executable are separate installations. |
| Ligand preparation fails | Inspect 3D coordinates, explicit hydrogens, bond orders, unsupported atom types and state enumeration. Review Meeko stderr. |
| Duplicate ligand names | Rename source files; SDF record numbers are appended to source stems. Use a fresh output directory for another run. |
| Empty/failed docking output | Check the per-ligand manifest, return code, receptor/ligand PDBQT and box config. Resolve failed runs before ranking. |
| Pose at a box wall | Inspect alignment and site placement. Expand or recenter the box and compare reruns. |
| Unstable poses across seeds | Increase sampling; inspect flexible rings and receptor states. Record the tested settings and pose comparison. |
| Implausible interactions | Review ligand charge/tautomer/stereo, receptor protonation, retained waters/metals and steric clashes. |
| Pose export fails | Check Meeko SMILES/mapping remarks and `mk_export.py` stderr; retain PDBQT and status rather than presenting a successful SDF export. |

For covalent bonding, unusual metal coordination or major receptor motion, choose and validate a protocol designed for that chemistry.
