# WBM Fairchem fine-tuning example

The upstream example fine-tunes UMA on labelled high-energy crystal structures
from the [WBM softening dataset](https://figshare.com/articles/dataset/WBM_high_energy_states/27307776?file=50005317).
Supply a JSON subset containing structure, energy, force and raw VASP stress
labels; the original private subset is not bundled.

From the skill directory:

```bash
bash examples/fairchem-wbm-finetune/run.sh /absolute/path/to/WBM_subset.json /absolute/path/to/new_run
```

The runner prepares databases, generates the configuration, trains for 10 epochs,
and extracts metrics. It converts raw VASP kB stress to eV/Å³ with the factor
`-1/1602.1766208`. Remove that option for data already in eV/Å³.
The supplied YAML and training history are upstream example artifacts;
new results are written to the selected run directory.
For individual commands and input requirements, see [SKILL.md](../../SKILL.md).
