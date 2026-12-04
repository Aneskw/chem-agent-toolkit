---
name: ml-fairchem-finetune
description: Fine-tune Fairchem machine learning interatomic potentials (UMA, ESEN) on custom datasets.
metadata:
  category:
  - machine-learning
  venv:
  - fairchem
---

# Fairchem fine-tuning

Prepare labelled JSON structures with energies (eV), forces (eV/Å), and stress
(eV/Å³). Model weights and the Fairchem environment are required.

Run from this skill directory and set `CLAUDE_SKILL_DIR` to its absolute path.
Data preparation and configuration generation are separate commands:

```bash
export CLAUDE_SKILL_DIR="$PWD"
OUT="$PWD/research/fairchem_finetuning"
bash "$CLAUDE_SKILL_DIR/scripts/_vendor/venv/run" fairchem python "$CLAUDE_SKILL_DIR/scripts/prepare_fairchem_data.py" \
    --data /path/to/training_data.json --val-split 0.1 --seed 42 --output-dir "$OUT"
bash "$CLAUDE_SKILL_DIR/scripts/_vendor/venv/run" fairchem python "$CLAUDE_SKILL_DIR/scripts/generate_fairchem_config.py" \
    --data-metadata "$OUT/dataset_metadata.json" --model uma-s-1p1 --task-name omat \
    --epochs 10 --lr 1e-4 --batch-size 2 --freeze-backbone --output-dir "$OUT"
cd "$OUT"
export PYTHONPATH="$OUT${PYTHONPATH:+:$PYTHONPATH}"
bash "$CLAUDE_SKILL_DIR/scripts/_vendor/venv/run" fairchem fairchem \
    -c uma_sm_finetune_template.yaml job.run_dir="$OUT/runs" +job.timestamp_id=run_10ep > train.log 2>&1
bash "$CLAUDE_SKILL_DIR/scripts/_vendor/venv/run" fairchem python "$CLAUDE_SKILL_DIR/scripts/extract_fairchem_logs.py" \
    --log "$OUT/train.log" --task-name omat --output-dir "$OUT/results"
```

- Data preparation accepts `--data`, `--val-data`, `--val-split`, `--seed`,
  `--linref-coeff`, `--vasp-stress-conversion`, and `--output-dir`. It writes
  extxyz data, `lmdb_output/` databases, and `dataset_metadata.json`.
- Configuration generation accepts the metadata path, model, task name,
  epochs, learning rate, batch size, freezing and scheduler options. Check
  `generate_fairchem_config.py --help` for their defaults. It writes the Hydra
  YAML, its data templates, and a training runner into the selected directory.
- Use `--task-name omol` for molecular tasks and `omat` for materials.
- For raw VASP stress in kB, add `--vasp-stress-conversion` during data
  preparation; it multiplies by `-1/1602.1766208`. Omit it for stress already
  expressed in eV/Å³.
- Use a fresh output directory: preparation recreates its LMDB data.
- Compare validation energy, force and stress errors against the base model.

See [the WBM example](examples/fairchem-wbm-finetune/README.md).

---
**Author:** Bowen Deng
**Contact:** [GitHub @learningmatter-mit](https://github.com/learningmatter-mit)

## Source

Adapted from [learningmatter-mit/AtomisticSkills](https://github.com/learningmatter-mit/AtomisticSkills/blob/0aee5ec716616344a5420af74a6c43cf92fdc9ce/skills/ml-fairchem-finetune/SKILL.md) at `0aee5ec716616344a5420af74a6c43cf92fdc9ce`. Local changes cover package paths, required support files, and the selected workflow scope.

Upstream terms: [LICENSE](LICENSE).
