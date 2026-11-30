# aimat-agent-skills

Source: [aimat-lab/agent-skills](https://github.com/aimat-lab/agent-skills) · `255436690891676f755d26e9f50cea368ea664fb`.

6 skill packages. Source attribution and license terms travel with each package.

| Skill | Use |
| --- | --- |
| [xtb](xtb/SKILL.md) | Run semiempirical tight-binding quantum-chemistry calculations with the Grimme group's xtb program from the command line: single-point energies, geometry optimizations (--opt), vibrational frequencies and thermochemistry (--hess/--ohess), implicit solvation (ALPB/GBSA), and method selection... |
| [chem-mat-database](chem-mat-database/SKILL.md) | Discover, download, and load chemistry & materials-science datasets from the ChemMatData database using the chem_mat_data package (PyPI: chem_mat_database) — both its `cmdata` command-line interface and its Python loading API. Covers browsing the catalog (`cmdata list/info/stats`), downloading... |
| [mol-gnn](mol-gnn/SKILL.md) | Train graph neural networks (GNNs) for molecular property prediction with PyTorch Geometric, using the chem_mat_data library to featurize molecules (SMILES -> graph). Covers turning a CSV of SMILES + target columns into PyG Data objects via MoleculeProcessing, choosing an architecture... |
| [megan-xai](megan-xai/SKILL.md) | Train a MEGAN self-explaining graph neural network on a new molecular dataset (a CSV of SMILES + target values) and judge whether the resulting explanations are usable. Use when asked to train MEGAN, build an explainable molecular property-prediction model, produce attribution/explanations for a... |
| [md-multiatoms](md-multiatoms/SKILL.md) | Run molecular-dynamics (MD) simulations with ASE, scaled by the multiatoms package for batched, parallel dynamics on a GPU: replicate a structure into many systems and batch their force evaluations into one GPU forward pass. Covers writing a ModelManager to drive any interatomic potential (a... |
| [autoslurm](autoslurm/SKILL.md) | Submit and monitor Slurm jobs with AutoSlurm (the `aslurm` / `aslurmx` CLI), which packs many commands into few jobs from a YAML template config. Use when running `aslurm`, launching a parameter sweep or hyperparameter grid on a cluster, packing tasks onto GPUs, picking/writing an aslurm config,... |
