# Skill library integration

Use this guide for manual integration of existing skills across batches. Apply the
[minimum content requirements](minimum.md) and [packaging rules](packaging.md) to the resulting packages.

## 1. Compare and group

Preserve the original packages before editing. Compare incoming skills with the existing library,
reading each candidate's instructions, scripts and supporting files. Names and tool matches help
locate candidates; determine overlap from the actual workflows.

| Dimension | Merge when | Keep separate when |
| --- | --- | --- |
| User goal | They solve the same problem | Research questions or deliverables differ |
| Core procedure | Most steps are shared, with localized differences | Only setup or file loading is shared |
| Inputs and outputs | Inputs can be unified and result meanings remain clear | Similar fields represent different scientific quantities or incompatible results |
| Method differences | Declared inputs or context select a clear branch | Combining methods makes selection ambiguous or encourages invalid substitution |
| Reading cost | A shared procedure plus one relevant branch is sufficient | Most users must read unrelated procedures to complete their task |

Resolve conflicting instructions against their sources. Select the supported target version and
verify its commands, defaults, units and output schema; changing a version label does not migrate
an interface. Retain distinct version routes only when their use conditions are explicit.

## 2. Rebuild the package

Define the retained task and entry points before rewriting. Support users starting from raw inputs,
prepared inputs or valid intermediate results as appropriate, so completed stages can be skipped.

| Location | Content |
| --- | --- |
| `SKILL.md` | Selection, required inputs, shared procedure, branch choices, essential checks and deliverables |
| `references/` | Substantial conditional detail, linked where needed; explain what changes rather than repeating the entire workflow |
| `scripts/` | Reusable execution or transformation that reduces work compared with reconstructing code |
| `assets/` | Reusable input templates, configurations or other materials consumed during execution |

Consolidate repeated steps. Express parameter-only differences as settings, schemas or templates,
including required fields, units, defaults and compatibility constraints. Preserve branches that
change the procedure or interpretation. Do not combine scientifically incompatible settings or
turn illustrative values into universal defaults.

Extract useful details from all source packages rather than retaining the longest one unchanged.
Relocating complete old skills into references does not replace content consolidation:
extract shared steps and retain the relevant differences.

For each original task, identify its path in the new package, its replacement, or an explicit scope
change. Archiving a procedure does not preserve its runtime capability. Keep necessary task coverage
through concise templates or branches; record removed coverage in the integration notes.

Add a script when the benefit exceeds its dependency, input-preparation, invocation and result-checking
costs. Document its entrypoint, complete call, inputs, outputs, units, mutations and overwrite behavior.
Keep scientific choices explicit and represent missing data or failures as such. Do not invent a CLI
or API for GUI-only software.

Each package must work with its declared external dependencies, without relying on private build
files, the authoring conversation or another skill's implementation.

## 3. Verify the result

- **Structure:** Check folder/frontmatter names, imports, local links and anchors, required files,
  example commands and catalog paths. Inspect callers before removing or renaming a resource.
- **Scripts:** Run representative inputs and check observable outputs, numerical conventions and
  consequential failure cases. Use independent expected values or invariants where appropriate.
  Syntax checks and mocked interfaces do not establish target-tool execution.
- **Workflow:** Walk through representative tasks from their actual starting inputs to the requested
  artifacts. Include an intermediate-result entry point and missing-input cases where relevant.
  Check branch selection, handoffs, essential fields and result interpretation. Run the target workflow
  when its environment is available; record untested behavior rather than presenting it as verified.

Keep the verification record concise: original-to-final mapping, consequential decisions, coverage
changes and checks performed.

## 4. Classify and publish

Use the collection and application-scope categories in the [skill library](../../skills/README.md).
Give each package one canonical location. Prefer tool-prefixed, task-oriented names, with matching
directory and frontmatter names.

Update affected links, README entries and catalogs without duplicating package instructions. Keep
catalogs focused on locations and necessary source attribution; preserve licenses and required notices.
Store original packages, comparison notes and verification records outside the checkout.

For remote synchronization, back up the existing collection, restrict replacement to the authorized
directory, remove superseded entries and verify the transferred contents.
