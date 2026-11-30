# Chromatography Data Analysis Workflow

Use this workflow for GC, HPLC/UHPLC, IC, SEC/GPC, SFC, CE, detector traces,
peak tables, calibration/QC data, purity profiles, and chromatographic figures.

## Contents

- Request and route user data
- Inventory and validate files
- Process traces and select analyses
- Generate supported figures
- Package auditable results

## When data are missing

Do not discuss expected peaks as if measured. Ask once with this compact prompt,
then continue automatically when files arrive:

> 请上传现有色谱数据，优先为 CSV/TSV/XLSX 数值导出；也可上传仪器原始文件、
> 峰表、校准/QC 表、PDF 或截图。原始曲线至少需要时间和信号列；多样品请附
> sample_id，多个波长/离子/检测器请附 channel。若方便，再提供样品分组、
> 空白/QC/标准品身份、进样顺序、色谱方法、目标化合物及分析目的。资料不全
> 也可直接上传，我会先盘点可分析范围并标明限制。

Offer these copyable templates when useful:

- `../../nature-chemistry/assets/chromatography-long-template.csv`
- `../../nature-chemistry/assets/chromatography-peak-table-template.csv`
- `../../nature-chemistry/assets/chromatography-calibration-template.csv`

## Input routes

| Supplied data | Action |
|---|---|
| Native vendor files | Preserve originals; request or create a loss-aware numeric export without overwriting source files |
| Long CSV/TSV with time and signal | Run the bundled diagnostic peak workflow; retain original and processed traces |
| Wide CSV/TSV with time plus trace columns | Treat each non-time numeric column as a trace; verify column-to-sample mapping |
| Peak/integration table | Audit integration and units; do not re-detect peaks unless raw traces are also available |
| Calibration, standards, blanks, QC and sample table | Fit and validate quantification, then calculate sample results and uncertainty |
| LC/GC–MS features or spectra | Also load `mass-spectrometry-and-separations.md`; keep adduct, ion, transition and identity levels |
| SEC/GPC distributions | Preserve calibration chemistry, detector model, relative/absolute molar-mass basis and dn/dc assumptions |
| PDF/image only | Perform qualitative visual audit or digitization with an explicit accuracy limit; do not claim exact area/purity from pixels |

## Stage 1 — Inventory and data integrity

1. Hash or otherwise identify source files and keep them immutable.
2. Map sample, batch, group, injection, channel, detector, wavelength/ion,
   blank/QC/standard status and injection order.
3. Check units, time monotonicity, duplicate/missing points, saturation, clipping,
   discontinuities, drift, negative values, detector changes and inconsistent
   sampling intervals.
4. Separate experimental units from preparations and repeat injections.
5. Report missing metadata without blocking analysis that remains valid.

## Stage 2 — Trace processing

Predefine processing and preserve every parameter:

- blank subtraction and alignment;
- baseline model and window/knots;
- smoothing/filter and window;
- peak threshold, minimum width/distance and shoulder handling;
- integration boundaries and manual edits;
- normalization basis.

Use `../../../../../scripts/_vendor/skills/nature-chemistry/scripts/analyze_chromatography.py` for dependency-free
diagnostic baseline correction, peak detection, integration, FWHM, area percent,
and SVG plots. Treat its output as a reproducible starting point, not a replacement
for method-specific integration review.

Never hide materially different conclusions produced by plausible baseline,
smoothing, alignment or peak-boundary choices. Keep a sensitivity comparison when
results depend on those choices.

## Stage 3 — Analysis selection

### Separation and system suitability

Calculate only when definitions and required inputs are available: retention time,
retention factor, selectivity, resolution, width, tailing/asymmetry, efficiency,
plate height, signal-to-noise, carryover and retention-time drift. Preserve the
exact formula and width convention.

### Purity and impurity profile

Report area percentage only as detector-response area percentage. Do not equate it
with mass fraction or universal chemical purity without response-factor,
co-elution and detector-coverage evidence. Compare blank, standard, orthogonal
channel and MS evidence.

### Quantification

Audit blank, calibrators, internal standard, weighting/model, residuals,
back-calculation, range, recovery, matrix effect, precision, dilution, stability,
LOD/LOQ and uncertainty before calculating sample concentration. Do not select a
calibration model from `R²` alone.

### Group, batch and time-course comparison

Use the independent sample/batch as `n`; model technical injections as repeat
measurements. Compare aligned peak areas/heights or validated concentrations with
uncertainty. Keep missing peaks, censored values and unmatched features explicit.

## Stage 4 — Automatic figure set

Create only figures supported by supplied data:

1. raw chromatogram overlay, preserving signal units;
2. baseline-corrected or normalized overlay, clearly labelled;
3. annotated representative traces with integration boundaries;
4. retention-time/area heatmap or aligned peak matrix for multiple samples;
5. calibration curve with residual panel and validation/QC points;
6. blank/carryover and QC drift/control chart in injection order;
7. concentration, purity-profile or group-comparison plot with independent points
   and intervals;
8. SEC/GPC molar-mass distribution only when its calibration/detector basis is known.

Do not use smoothed traces as raw data, dual axes that hide scale differences, or
normalization that removes a biologically/chemically meaningful total-signal change.
Use `nature-figure` for publication styling after diagnostic plots and tables pass
the chemistry QA gate.

## Deliverable

Return:

```text
data inventory and limitations
processing parameter record
processed trace table
peak/integration table
calibration/QC or comparison statistics when available
diagnostic and publication-ready figures
chemical interpretation with claim levels
unresolved co-elution, identity, response-factor and uncertainty risks
```
