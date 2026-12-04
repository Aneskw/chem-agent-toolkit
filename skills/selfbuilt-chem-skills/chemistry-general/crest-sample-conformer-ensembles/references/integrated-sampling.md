# Integrated tblite sampling

Use this **instead of** the main external-xTB sampling command, then return to [ensemble inspection, sorting and export](../SKILL.md). Requires the CREST 3.0.2 Linux binary with integrated tblite; a separate xTB executable is unnecessary for this search. Obtain the [tagged distribution](https://github.com/crest-lab/crest/releases/tag/v3.0.2). Input geometry, charge/spin, fresh-directory and topology-reference requirements are shared with the main workflow.

Save `input.toml` beside the prepared `struc.xyz`:

```toml
input = "struc.xyz"
runtype = "imtd-gc"
threads = 4

[cregen]
ewin = 6.0

[calculation]
[[calculation.level]]
method = "gfn2"
charge = 0
uhf = 0
```

Replace geometry path, threads and state with the supplied values. `uhf` is N-alpha minus N-beta, not multiplicity. `ewin` is the retention window in kcal/mol, not a sampling guarantee. For ALPB water, add `alpb = "h2o"` inside the same calculation-level block. ALPB differs from the legacy GBSA route; do not transfer solvent keywords or assume identical energies between them.

```sh
crest input.toml > crest.out 2>&1
```

Paths resolve from the calculation directory. Inspect echoed method, charge, threads, solvent and window; zero UHF may not be printed. Unknown TOML keys are errors in 3.0.2. Apply the common completion/ensemble checks. `crest.energies` records one-based conformer indices and relative kcal/mol values; conformer XYZ comments contain total search energies in hartree. Conformer and rotamer numbering can differ. Use the main splitter on the chosen ensemble and retain its original comments.

The main CREGEN/coverage-aware clustering commands are a separate postprocessing stage. Keep consistent atom order, charge and spin, and use the retained ensemble's energies; changing the retained window cannot recover discarded candidates. See the [official sampling example](https://crest-lab.github.io/crest-docs/page/examples/example_1.html).
