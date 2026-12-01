---
name: drug-molecular-fingerprints
description: Compute Morgan/ECFP fingerprints, Tanimoto similarity, and optional Butina clusters/heatmaps for small-molecule comparison.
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

Fingerprinting and clustering use the same radius, bit length, chirality and feature settings. Clusters reference original input rows; invalid structures are excluded from clustering.

For shell execution, use `python scripts/run_tool.py SERVER TOOL key=value ...` from this package. The named server implementations and their local Python dependencies are bundled. Install the third-party Python/model dependencies for the upstream environment first.


# Molecular Fingerprints

<!-- mcp-tools-note -->
> [!NOTE]
> Steps written `server.tool` are MCP tool calls: `drugdisc.compute_molecular_fingerprints` is the `compute_molecular_fingerprints`
> tool of the `drugdisc` server (`mcp__drugdisc__compute_molecular_fingerprints`, or
> `mcp__plugin_atomistic-skills_drugdisc__compute_molecular_fingerprints` when installed as a plugin).
> Without a connected server, run the same tools from the shell. Tools named in
> one command share a process, so a model loaded by `load_model` stays loaded:
>
> ```bash
> python ${CLAUDE_SKILL_DIR}/scripts/run_tool.py drugdisc compute_molecular_fingerprints key=value
> ```

## Goal
To compute circular Morgan fingerprints (ECFP-style; default ECFP4 with radius=2) for a set of compounds, then calculate pairwise Tanimoto similarity for library comparison. Optionally perform Butina clustering for diversity analysis and generate a similarity heatmap for small sets.

This skill is commonly used for hit expansion, SAR triage, compound library diversity assessment, and applicability-domain style analysis.

## Instructions

The drugdisc MCP server provides a `compute_molecular_fingerprints` tool that can be called directly:

**Basic usage with SMILES file:**
```bash
drugdisc.compute_molecular_fingerprints(
    smiles_file="compounds.smi",
    radius=2,
    fp_size=2048,
    compute_similarity=True,
    output_file="similarity.json"
)
```

**With Butina clustering:**
```bash
drugdisc.compute_molecular_fingerprints(
    smiles_file="library.smi",
    cluster=True,
    cluster_cutoff=0.7,
    output_file="clustered.json"
)
```

**With similarity heatmap (small molecule sets, ≤250 compounds):**
```bash
drugdisc.compute_molecular_fingerprints(
    smiles_file="hits.smi",
    save_heatmap="heatmap.png",
    output_file="similarity.json"
)
```

**Feature Morgan (FCFP-like) fingerprints:**
```bash
drugdisc.compute_molecular_fingerprints(
    smiles_file="compounds.smi",
    use_features=True,
    output_file="fcfp_similarity.json"
)
```

**Chirality-aware fingerprints:**
```bash
drugdisc.compute_molecular_fingerprints(
    smiles_file="enantiomers.smi",
    use_chirality=True,
    output_file="chiral_sim.json"
)
```

## Examples

### SMILES file format

```text
CCO	ethanol
CCCO	propanol
c1ccccc1	benzene
c1ccc(cc1)O	phenol
```

### Basic similarity analysis

```bash
drugdisc.compute_molecular_fingerprints(
    smiles_file="${CLAUDE_SKILL_DIR}/examples/compounds.smi",
    output_file="similarity.json"
)
```

### Diversity-based clustering for library selection

```bash
drugdisc.compute_molecular_fingerprints(
    smiles_file="screening_library.smi",
    cluster=True,
    cluster_cutoff=0.5,
    output_file="diverse_clusters.json"
)
```

## Output Format

The tool returns a JSON with:
- `n_compounds`: Total number of input compounds
- `n_valid`: Number of successfully processed compounds
- `compounds`: List of compound info (SMILES, name, validity, fingerprint bits)
- `similarity_matrix`: Pairwise Tanimoto similarity (if `compute_similarity=True`)
- `clusters`: Butina clustering results (if `cluster=True`)

## Constraints

- **MCP Server**: Requires `drugdisc` MCP server
- **Dependencies**: RDKit (Chem, rdFingerprintGenerator, DataStructs, ML.Cluster.Butina)
- **SMILES file format**: One molecule per line, `SMILES[whitespace]NAME` (NAME optional), `#` for comments
- **Fingerprint defaults**: Morgan radius=2 (ECFP4-like), 2048 bits
- **Heatmap rendering**: Limited to ≤250 compounds due to memory constraints
- **Similarity metric**: Tanimoto coefficient (Jaccard index for bit vectors)
- **Clustering algorithm**: Butina (leader-picker style); cutoff = similarity threshold (not distance)
---

**Author:** Matthew Cox
**Contact:** [GitHub @mcox3406](https://github.com/mcox3406)


## Source

Adapted from [learningmatter-mit/AtomisticSkills](https://github.com/learningmatter-mit/AtomisticSkills/blob/0aee5ec716616344a5420af74a6c43cf92fdc9ce/skills/drug-molecular-fingerprints/SKILL.md) at `0aee5ec716616344a5420af74a6c43cf92fdc9ce`. Local changes cover package paths, required support files, and the selected workflow scope.

Upstream terms: [LICENSE](LICENSE).
