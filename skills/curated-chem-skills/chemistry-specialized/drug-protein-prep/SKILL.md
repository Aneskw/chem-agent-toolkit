---
name: drug-protein-prep
description: Prepare macromolecular receptor structures (PDB/mmCIF or RCSB PDB ID) for docking or simulation by fixing common structure issues and adding hydrogens.
metadata:
  category:
  - drug-discovery
  venv:
  - cpu
---

Resolve `${CLAUDE_SKILL_DIR}` to the directory containing this file. When running Bash commands from that directory, set `export CLAUDE_SKILL_DIR="$PWD"`.

## Local execution

Run from the package directory in the upstream scientific environment. The package-local `scripts/_vendor/venv/run` contains the upstream Linux/container launcher and environment specifications; use it to prepare the required environment. The `scripts/_vendor/src` tree contains the required tool implementations and shared modules. Configure model weights, API keys and scientific executables for the selected method.

## Package use

For shell execution, use `python scripts/run_tool.py SERVER TOOL key=value ...` from this package. The named server implementations and their local Python dependencies are bundled. Install the third-party Python/model dependencies for the upstream environment first.


# protein-prep

<!-- mcp-tools-note -->
> [!NOTE]
> Steps written `server.tool` are MCP tool calls: `drugdisc.convert_to_pdbqt` is the `convert_to_pdbqt`
> tool of the `drugdisc` server (`mcp__drugdisc__convert_to_pdbqt`, or
> `mcp__plugin_atomistic-skills_drugdisc__convert_to_pdbqt` when installed as a plugin).
> Without a connected server, run the same tools from the shell. Tools named in
> one command share a process, so a model loaded by `load_model` stays loaded:
>
> ```bash
> python ${CLAUDE_SKILL_DIR}/scripts/run_tool.py drugdisc convert_to_pdbqt key=value
> ```

## Goal
To prepare protein (and optionally nucleic acid) receptor structures for molecular docking (e.g., AutoDock Vina) by:
1) retrieving coordinates from RCSB PDB (optional),
2) fixing common structural issues (missing atoms, nonstandard residues),
3) adding hydrogens at a target pH.

> **Note**: This skill handles structure cleanup and protonation. To convert the result to **PDBQT** for docking, use the `drugdisc.convert_to_pdbqt` tool.

## Instructions

### 1. Prepare a receptor to PDB (Cleanup + Hydrogens)

This script manages missing atoms, nonstandard residues, and protonation.

```bash
bash ${CLAUDE_SKILL_DIR}/scripts/_vendor/venv/run cpu+openmm python ${CLAUDE_SKILL_DIR}/scripts/prepare_protein.py \
  --pdb_id 1iep \
  --chains A \
  --ph 7.0 \
  --heterogens none \
  --missing_residues ignore \
  --output_dir protein_prep/
```

### 2. Convert to PDBQT (for AutoDock Vina)

Use the MCP tool to convert the prepared PDB to PDBQT format.

```bash
drugdisc.convert_to_pdbqt(
    input_data="protein_prep/1IEP_prepared.pdb",
    output_path="protein_prep/1IEP.pdbqt",
    input_type="pdb"
)
```

### 3. Keep cofactors/metal ions

```bash
bash ${CLAUDE_SKILL_DIR}/scripts/_vendor/venv/run cpu+openmm python ${CLAUDE_SKILL_DIR}/scripts/prepare_protein.py \
  --pdb_id 1iep \
  --chains A \
  --heterogens non-water \
  --delete_resname SO4 GOL \
  --output_dir protein_prep_keep_cofactors/
```

### 4. Use a biological assembly (recommended when oligomerization matters)

```bash
bash ${CLAUDE_SKILL_DIR}/scripts/_vendor/venv/run cpu+openmm python ${CLAUDE_SKILL_DIR}/scripts/prepare_protein.py \
  --pdb_id 1iep \
  --assembly 1 \
  --chains A \
  --output_dir protein_prep_assembly1/
```

### 5. Prepare from a local structure file

```bash
bash ${CLAUDE_SKILL_DIR}/scripts/_vendor/venv/run cpu+openmm python ${CLAUDE_SKILL_DIR}/scripts/prepare_protein.py \
  --pdb_file receptor.pdb \
  --heterogens none \
  --output_dir protein_prep_local/
```

### 6. Validate the output (strongly recommended)

After preparation:

* Inspect the JSON summary for **missing residues**, **nonstandard residue replacements**, and **atoms added**.
* Visually inspect the binding site and check for:
  * correct oligomeric state,
  * retained/removed cofactors and metal ions,
  * sensible protonation (especially histidines),
  * alternate locations resolved appropriately.

If protonation is critical, consider a hydrogen optimization / pKa-aware tool (e.g., Reduce/Reduce2, PROPKA/PDB2PQR/H++), then regenerate PDBQT from the protonated receptor.

## Examples

### Full Workflow: HIV-1 Protease

1. Prepare the structure:

```bash
bash ${CLAUDE_SKILL_DIR}/scripts/_vendor/venv/run cpu+openmm python ${CLAUDE_SKILL_DIR}/scripts/prepare_protein.py \
  --pdb_id 1hsg \
  --chains A B \
  --heterogens none \
  --ph 7.0 \
  --output_dir hiv_prep/
```

2. Convert to PDBQT:

```bash
drugdisc.convert_to_pdbqt(
    input_data="hiv_prep/1HSG_prepared.pdb",
    output_path="hiv_prep/1HSG.pdbqt",
    input_type="pdb"
)
```

## Constraints

* **Environment**: Requires `cpu+openmm`.
* **Core dependencies**: `pdbfixer`, `openmm`.
* **Protonation**: Default pH-based hydrogen addition is a baseline.
* **Missing residues**: By default, missing residues are ignored to avoid introducing uncertain loop models.
* **PDBQT**: PDBQT conversion is delegated to the `drugdisc.convert_to_pdbqt` tool (which uses Meeko).
---

**Author:** Matthew Cox
**Contact:** [GitHub @mcox3406](https://github.com/mcox3406)


## Source

Adapted from [learningmatter-mit/AtomisticSkills](https://github.com/learningmatter-mit/AtomisticSkills/blob/0aee5ec716616344a5420af74a6c43cf92fdc9ce/skills/drug-protein-prep/SKILL.md) at `0aee5ec716616344a5420af74a6c43cf92fdc9ce`. Local changes cover package paths, required support files, and the selected workflow scope.

Upstream terms: [LICENSE](LICENSE).


Consolidated source record: [SOURCES.md](SOURCES.md).
