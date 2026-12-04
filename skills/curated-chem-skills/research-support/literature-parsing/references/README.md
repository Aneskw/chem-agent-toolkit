# PDF parsing usage

Install MinerU and its pipeline dependencies in the selected Python environment.
Run from this skill directory:

```bash
python scripts/literature_parsing.py --input paper.pdf --output ./parsed --method auto
python scripts/literature_parsing.py --input scanned.pdf --output ./scanned --method ocr --lang en --device cpu
```

`--method` accepts `auto`, `txt`, or `ocr`; `--device` accepts `cpu` or `cuda`.
Use `--quiet` to reduce wrapper output. Parsing produces Markdown, extracted
images and a metadata JSON file. This wrapper processes the document as a
whole; inspect or copy the images and metadata from its output afterward.
