# Sources and terms

Locally consolidated from the pinned packages below. Changes include a rewritten entrypoint, selected workflow recipes and corrected/standalone helpers. Original authors retain their copyrights. Source license notices are retained in [licenses/](licenses/).

Source-specific terms and copyright notices are retained under `licenses/<original-package>/`. Copied K-Dense, Deep-Matter and Atomistic material uses the supplied MIT licenses; SciAgent material is CC BY 4.0. Google code is Apache-2.0 and other Google material is CC BY 4.0. Software and retrieved data retain their own terms.

| Original package | Pinned source | Use |
| --- | --- | --- |
| `drug-db-pubchem` | [learningmatter-mit/AtomisticSkills](https://github.com/learningmatter-mit/AtomisticSkills/tree/0aee5ec716616344a5420af74a6c43cf92fdc9ce/skills/drug-db-pubchem) | Standalone HTTP client and identifier/property/SDF CLI; removed framework logging |
| `pubchem-compound-search` | [jaechang-hits/SciAgent-Skills](https://github.com/jaechang-hits/SciAgent-Skills/tree/65d6ceb875e20b751ffb3a6d8ee19516558789e1/skills/structural-biology-drug-discovery/pubchem-compound-search) | Identity checks, response envelopes and bounded ListKey polling |
| `pubchem-database` | [google-deepmind/science-skills](https://github.com/google-deepmind/science-skills/tree/370f8f33e5bb27dffe8289ea9bdec436686613ce/skills/pubchem_database) | Annotation, assay, xref and structure-search command interfaces; shared HTTP client replaces polite-http |
