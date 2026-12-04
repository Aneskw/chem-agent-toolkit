---
name: flowjo-compare-ros-probe-fluorescence
description: Compare sample-level BODIPY-C11 or DCF probe fluorescence in FlowJo 11.2 from acquired FCS files, with supplied channel and population definitions, explicit statistics, and reviewable tables and plots.
---

# Compare ROS-probe fluorescence in FlowJo

Produce a live per-sample fluorescence table and graphical review for one probe at a time. Keep the population, fluorescence parameter and named statistic explicit: “MFI” alone is ambiguous. This workflow summarizes continuous probe fluorescence; it does not quantify Annexin V/PI populations or infer absolute ROS concentrations.

## Environment and input contract

Use licensed **FlowJo 11.2 (11.2.0), Windows GUI**. Obtain it from the [official download and setup page](https://www.flowjo.com/flowjo/download) and sign in through the BD Access Portal client with a licensed account; a trial is available there. The vendor directs customers in China to [its regional installer site](https://flowjo.bectondickinson.cn/). Windows requirements: Windows 10/11, Core i7 or better with at least four cores, 16 GB RAM (32 GB recommended), GPU memory of at least 4 GB, and a 1920×1080 or better display.

Have these inputs before calculating comparisons:

- Locally accessible `.fcs` files and controls, with a sample map containing unique sample ID, treatment, biological replicate, probe and acquisition batch. Retain technical-replicate identities if present.
- Verified probe identity and the exact acquired fluorescence parameter for the specified readout, including area/height choice and compensation/unmixing status. Detector names are dataset-specific; a generic label such as FITC is insufficient to establish probe identity.
- Compatible acquisition settings within each comparison and an established, applicable compensation/unmixing result where required. Acquisition, staining and establishing that correction are external preparation. Confirm that it is applied to the intended files and use the corresponding corrected parameter; do not double-correct preprocessed data. If this preparation is unresolved, complete it using the [vendor compensation/unmixing documentation](https://www.flowjo.com/docs/flowjo11/compensation-and-unmixing-2) before interpreting comparisons.
- A supplied population specification: gate ancestry, axes and criteria for cells and singlets, any further exclusions, and any assay event-count requirement. Do not infer doublet exclusion from a scatter label alone.
- A named fluorescence statistic and a display transform/range suitable for the assay. If the statistic is open to choice, **Median** is the documented example below, not a recovered publication setting.

Select the mode from the acquired assay:

| Mode | Required readout specification | Output identity |
|---|---|---|
| BODIPY-C11 lipid probe | Supplied BODIPY-C11 fluorescence channel for the intended assay readout | BODIPY-C11 + parameter + population + statistic |
| DCF cytosolic probe | Supplied DCF fluorescence channel, with the probe/reagent identity recorded in the sample map | DCF + parameter + population + statistic |

Both modes use the same procedure. Keep their groups and tables distinguishable. This path reports a specified single-channel fluorescence summary. It does not derive a BODIPY channel ratio, subtract background or normalize to a control; those require a separately established analysis definition. Neither the channel nor the direction of an assay-specific biological effect should be guessed from the probe name.

## Complete example

Replace the example filenames, labels and hierarchy with the supplied assay definitions. For example, local `C:/analysis/ros/fcs/` contains `vehicle_rep1.fcs`, `treated_rep1.fcs` and the remaining biological replicates for one probe. The sample map supplies their treatments and replicate IDs; `Cells > Singlets` is an example hierarchy, and `probe_parameter` below means the exact verified FCS parameter, not text to enter literally.

1. **Load and group.** Drag files into the sample pane or click **Add Samples**. Create a group with **Create Group**, name it for the probe and compatible acquisition batch, and drag the appropriate samples into it. Keep one row per acquired sample; pooling events across replicates would change the unit of analysis. Groups are hierarchical and gates pass downstream to subgroups, so place gates only at the appropriate common group level.

2. **Build the supplied hierarchy in Graphs.** Select a sample and open **Graphs**. Choose the specified scatter axes using the axis dropdowns. Select the required gate tool, draw the supplied cell gate and name it `Cells` in this example. Select that population before switching to the specified singlet-discrimination axes and drawing its child `Singlets` gate. Add further supplied exclusions in order. Use the **T** button or **Transforms** properties to set and record the assay display transform and range consistently across the comparison.

3. **Review gates and fluorescence across samples.** Copy/apply the hierarchy to its compatible group using the population right-click controls. Review each sample; edited gates appear bold. Use **Graphs → Graph Gallery → View by Sample** and select the final analysis population. In 11.2, **View Active Gate** can lock the gallery to parent parameters: use **View Target Population**, then drag the intended population into its target box. Inspect ancestry and sample-level gates; retain any justified deviations in the analysis record. Avoid **apply + resync** unless intentionally replacing sample-specific edits. Select `probe_parameter` and a histogram view for the final population. Check for empty populations, clipped/off-scale signal, and mixtures that a single central value could conceal. Keep the same parameter identity and display scale across matched samples.

4. **Create the sample table.** Open **Tables** and drag the group into the table to add sample rows. Drag the final analysis population into the table to add population columns. The default statistic is **frequency of parent**, which is not the fluorescence summary. Open **Table Statistics** properties, select the final population, select **Median**, select only `probe_parameter`, and click **Add Statistics**. Add **Count** for the same population through this panel as well. If the analysis specifies another statistic, select it explicitly rather than relabeling a median column. Remove unwanted default or duplicate columns. FlowJo 11.2 permits custom column names; use a label such as `BODIPY-C11 | Singlets | Median | <actual parameter>` or its DCF equivalent.

5. **Connect identifiers and review the live values.** In the table **Keywords** properties panel, select available treatment, biological-replicate and batch keywords and click **Add Keywords**. If metadata exists only in a separate sample map, retain that map with an unambiguous sample-ID join rather than guessing missing keywords. Keep the sample identifier visible. Verify that each expected sample has the intended population, count and fluorescence column. Tables are live and update when gates change; no table batching step is needed. Read the individual sample rows, keeping replicate summaries distinct from event-level statistics.

6. **Preserve plots and the analysis.** Open **Reports** and drag the final population from a sample hierarchy onto the canvas. Drop the matched population from another sample onto its plot to make an overlay; retain labeled axes and sample/probe identities. Add the table through the **Assets** properties panel. To repeat a report layout over the comparison group, use **Batch Options**, select the group, cadence and inclusion criteria, then **View batch**. Reports also update with gate changes. Use **File → Save As** to save the native v11 analysis at the chosen output path, for example `C:/analysis/ros/results/ros-comparison`. Retain the input FCS files and sample map with resolvable paths. A v10 workspace export omits tables, charts and reports and therefore cannot preserve this complete result.

## Read and hand off the result

Deliver the saved native analysis containing the per-sample live table and labeled review report, plus the sample map and a short analysis record naming the probe, exact parameter, correction state, gate hierarchy, statistic and transform/range. The table should expose sample/treatment/replicate identity, final-population **Count**, and the named fluorescence statistic. This workflow promises those native results; it does not depend on an undocumented spreadsheet export.

**Median** is the 50th percentile of event fluorescence in the selected population and is less sensitive to outliers than the mean. **Mean** is arithmetic mean. FlowJo's **Geom. Mean** is calculated in graph space to accommodate zeros/negative values; it is not a drop-in substitute for either. The vendor describes median as appropriate for linear or logarithmic displays, mean for linear scales, and geometric mean for log/biexponential displays. Record the statistic and scale rather than using an undefined “MFI.” See the [statistic definitions](https://www.flowjo.com/docs/flowjo11/tables-2/definitions-statistics-2) when selecting a different summary.

Count is the number of retained events, not an absolute cell concentration or a biological replicate count. A missing population/column or zero retained events cannot support a fluorescence comparison: inspect the file, hierarchy and table selections rather than interpreting a blank as zero fluorescence. Evaluate counts against the supplied assay requirement; do not invent a universal cutoff. Inspect clipped distributions before using a central value, and resolve acquisition/correction incompatibilities before pooling comparisons.

Compare summaries only within the same probe/readout and compatible acquisition context. Treat each biological replicate as a replicate, not each cell. Fluorescence differences are probe-associated measurements whose biological direction depends on the supplied assay readout. They are not calibrated absolute ROS concentrations, and BODIPY-C11 values cannot be interchanged with DCF values. Report unnormalized fluorescence unless a separately supported normalization is supplied; histogram height normalization in Reports changes a visualization and does not establish control-normalized fluorescence values.
