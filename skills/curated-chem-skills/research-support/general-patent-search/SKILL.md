---
name: general-patent-search
description: Search for patents by keyword, material name, or assignee using free data sources (Google Patents).
metadata:
  category:
  - general
  venv:
  - cpu
---

Resolve `${CLAUDE_SKILL_DIR}` to the directory containing this file. When running Bash commands from that directory, set `export CLAUDE_SKILL_DIR="$PWD"`.

## Local execution

Run from the package directory in the upstream scientific environment. The package-local `scripts/_vendor/venv/run` contains the upstream Linux/container launcher and environment specifications; use it to prepare the required environment. The `scripts/_vendor/src` tree contains the required tool implementations and shared modules. Configure model weights, API keys and scientific executables for the selected method.

# general-patent-search

## Goal
To retrieve patent information (titles, assignees, dates, and snippets) for specific materials, chemicals, or technologies to assess novelty, freedom-to-operate, and existing intellectual property landscapes. This skill uses Google Patents for free, global, no-key-required patent querying.

## Instructions

### 1. Identify Target and Scope
Determine exactly what you are searching for.
- Are you looking for a specific chemical? (e.g., "tetrafluoropropene")
- Are you looking for a specific company's IP? (e.g., assignee "SK Innovation")

### 2. Search Strategy (Google Patents)
Use the python script to query Google Patents. It will return global patents matching your query string.

```bash
bash ${CLAUDE_SKILL_DIR}/scripts/_vendor/venv/run cpu python ${CLAUDE_SKILL_DIR}/scripts/query_google_patents.py "query string" --limit 10
```

## Examples

Searching for recent global patents on a novel refrigerant by chemical name:
```bash
bash ${CLAUDE_SKILL_DIR}/scripts/_vendor/venv/run cpu python ${CLAUDE_SKILL_DIR}/scripts/query_google_patents.py "tetrafluoropropene OR HFO-1234yf" --limit 5
```

Searching for global patents assigned to SK Innovation regarding electrolytes:
```bash
bash ${CLAUDE_SKILL_DIR}/scripts/_vendor/venv/run cpu python ${CLAUDE_SKILL_DIR}/scripts/query_google_patents.py "assignee:(SK Innovation) AND electrolyte" --limit 5
```

## Constraints
- **Environments**: The script requires the `cpu` environment.
- **Google Patents Limits**: The scraping script is sensitive to IP rate-limiting. Do not set `--limit` excessively high (keep under 50).
- **Chemical Structures**: This tool performs **text-based** searches. It does not perform exact Substructure or Tanimoto similarity searches natively. You must provide textual synonyms (e.g., IUPAC names, trade names) for accurate chemical retrieval.

## References
- Google Patents: https://patents.google.com/

---

**Author:** Sathya Edamadaka
**Contact:** [GitHub @snme](https://github.com/snme)


## Source

Adapted from [learningmatter-mit/AtomisticSkills](https://github.com/learningmatter-mit/AtomisticSkills/blob/0aee5ec716616344a5420af74a6c43cf92fdc9ce/skills/general-patent-search/SKILL.md) at `0aee5ec716616344a5420af74a6c43cf92fdc9ce`. Local changes cover package paths, required support files, and the selected workflow scope.

Upstream terms: [LICENSE](LICENSE).
