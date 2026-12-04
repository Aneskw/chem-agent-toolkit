# Receptor preparation

1. Select the correct biological chain/assembly and an experimentally resolved binding site. Inspect missing residues/side chains, alternate locations, mutations and crystallographic contacts.
2. Decide which waters, ions, cofactors and bound partners belong to the docking model. Preserve the aligned original complex for reference-ligand coordinates and validation.
3. Prepare hydrogens and protonation states with an appropriate protein-preparation method. Inspect histidines, acidic/basic side chains and site-specific states.
4. Create rigid receptor PDBQT with Meeko. Confirm the output coordinates remain in the box/reference coordinate frame.

```bash
mk_prepare_receptor.py -i receptor_H.pdb -o receptor -p
```

To also emit Vina box files, use `-v --box_center X Y Z --box_size SX SY SZ`. Alternatively use the bundled `make_box.py` on the original complex/reference ligand. The ligand code can occur in several chains; inspect `--list-ligands` and residue selection before choosing.

For flexible side chains, Meeko can prepare separate rigid/flexible PDBQT files. The Python runner accepts them as `--receptor rigid.pdbqt --flex_receptor flex.pdbqt`. Keep the selected residue definitions, both output files and preparation settings together. Backbone motion requires a different modeling strategy.

AutoDock4 additionally needs AutoGrid affinity maps for the relevant ligand atom types. Follow the [official map tutorial](https://autodock-vina.readthedocs.io/en/latest/docking_basic.html). The bundled runners support Vina and Vinardo; use the official map workflow for AD4.

References: [Meeko receptor preparation](https://meeko.readthedocs.io/en/release/), [Vina tutorial](https://autodock-vina.readthedocs.io/en/latest/docking_basic.html).
