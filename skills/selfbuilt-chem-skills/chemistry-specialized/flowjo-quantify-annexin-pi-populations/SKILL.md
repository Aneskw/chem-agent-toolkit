---
name: flowjo-quantify-annexin-pi-populations
description: Quantify Annexin V/PI stain-defined populations from acquired FCS samples in FlowJo 11.2, with group-wide gating, sample review, explicit frequency denominators, event counts and saved gating views. Use when compensation and control-based cell, singlet and quadrant definitions are supplied.
---

# Annexin V/PI population analysis in FlowJo

Produce one sample-level live table containing all four stain-defined populations, their event counts and percentages of the specified analysis population, together with reviewable gating views and a saved analysis. Use this workflow for categorical Annexin V/PI measurements; continuous ROS-probe fluorescence requires a different analysis.

## Environment and prepared inputs

Use **FlowJo 11.2 (11.2.0 installer), Windows desktop GUI**. Obtain it from the [official download page](https://www.flowjo.com/flowjo/download) and sign in through the BD Access Portal client with a licensed account. The page directs customers in China to [the regional installer site](https://flowjo.bectondickinson.cn/). Windows requirements are Windows 10/11, Core i7 or better (at least four cores), 16 GB RAM, a GPU with at least 4 GB memory, and a 1920 × 1080 or better display. Installation, licensing, sample acquisition and assay/control preparation are external prerequisites.

Have these inputs before quantifying:

| Input | Required meaning |
|---|---|
| Local `.fcs` files | Treatment samples and the controls required by the assay specification; keep original files available alongside the saved analysis. Local disk access is preferred. |
| Sample map | Unique sample ID, FCS filename, treatment, dose and unit where applicable, time point, biological replicate and technical replicate. Preserve these identities in table rows or an accompanying keyed map. |
| Channel and compensation specification | Exact Annexin V and PI parameter names, established compensation and confirmation that the loaded samples use it, plus the required display transforms/ranges. Do not infer a channel solely from its position or assume spillover correction was applied. |
| Gating specification | Ordered cell and singlet gates, the measured scatter parameters needed for each, gate shapes/bounds, control identities, Annexin/PI positive-negative boundaries, and rules for any sample-specific adjustments. |
| Reporting specification | Named analysis population, denominator for every percentage, and any approved biological labels or combined population definition. |

Cell and singlet definitions and fluorescence thresholds are dataset-specific scientific inputs. A scatter cloud alone is not a reconstructable doublet-exclusion rule. If required parameters, compensation state or control definitions are unresolved, resolve that preparation before reporting frequencies. Do not add a PI-negative pre-gate that would remove populations the requested four-quadrant analysis is intended to count.

## Complete example: control and treatment replicates

Replace the example folder `D:\assay\annexin_pi`, group `AnnexinPI_run1`, filenames `vehicle_r1.fcs` and `treated_r1.fcs`, and population names with the supplied experiment. Additional samples and replicates follow the same path. The illustrative hierarchy is:

```text
Sample
  Cells                 supplied cell-selection gate
    Singlets            supplied singlet-selection gate; analysis denominator
      AVneg_PIneg
      AVpos_PIneg
      AVneg_PIpos
      AVpos_PIpos
```

If the supplied hierarchy has more ancestors, implement them in order and retain the designated denominator. Do not substitute these example names or a convenient default gate for the supplied scientific definition.

1. **Load and group.** Open FlowJo and use **Add Samples**, or drag the local FCS files into the sample pane. Create a group with **Create Group** (also available by right-clicking a group), name it `AnnexinPI_run1`, and drag compatible samples into it. Select that group before gating. Group gates propagate downstream to subgroups; use separate compatible groups when channel definitions or gate specifications differ.

2. **Build the supplied ancestry in Graphs.** Select **Graphs** and a representative/control sample. Choose the specified scatter parameters using the axis dropdowns. Select the specified rectangle, polygon or other gate tool, draw the supplied cell gate, and name it `Cells`. Double-click this gate to open its contents. Select the supplied singlet-discrimination axes, draw the supplied gate and name it `Singlets`. Verify the hierarchy and breadcrumb show `Cells > Singlets`. Repeat this parent-to-child procedure for any additional supplied gates. Confirm the loaded compensation and corrected fluorescence parameter mapping before proceeding.

3. **Create the four populations.** Open `Singlets`, put Annexin V on x and PI on y, and set the specified transforms/ranges with **[T]** or the Transforms properties panel. Choose **Quadrant** and place its shared center according to the supplied controls and thresholds. Quadrants are automatically named from axis parameters; rename their population nodes by right-clicking them to give explicit stain-status names. With these axes, lower left is `AVneg_PIneg`, lower right `AVpos_PIneg`, upper left `AVneg_PIpos`, and upper right `AVpos_PIpos`. Check the actual axes and names, rather than relying on quadrant numbers. All four must be direct children of `Singlets` for their default frequency-of-parent to mean percent of singlets.

4. **Review propagation on every sample.** New gates apply automatically to the selected group. In the Graph Gallery choose **View by Sample** and check the cell, singlet and Annexin/PI plots across controls and treatments; click any gallery plot to bring that sample into the Primary Plot. In 11.2, **View Active Gate** can show unchangeable parent parameters: use **View Target Population**, drag the intended population into its target box, and ensure its last-viewed parameters are the desired axes. For quadrant review target `Singlets` after viewing its Annexin/PI plot, so all four quadrants remain visible. Use **View by Ancestry** with a terminal population to inspect its upstream gates. Check that gates retain intended events across treatments and that thresholds still match the supplied controls. Make adjustments only under the supplied rules and record exceptions. Bold population formatting indicates edits on at least one sample. Right-click population actions can apply a gate to the group; **apply + resync** replaces modified gates, so use it only when those overrides should be replaced. Do not pool replicates with virtual concatenation for the sample-level result table.

5. **Build the table with explicit denominators.** Select **Tables** and drag `AnnexinPI_run1` into the table to add all samples as rows. Drag each of the four quadrant populations into it to add columns. The default statistic is **Freq. of Parent**: verify it is selected and that the parent is `Singlets`. In the **Table Statistics** properties panel select each quadrant population and **Count**, then click **Add Statistics**. Also add `Singlets` Count to make the denominator auditable. The intended table has a sample identifier, singlet count, four `% of Singlets` columns and four quadrant event-count columns. In 11.2 columns can be renamed to include these meanings.

   If the reporting specification instead names an ancestor that is not the direct parent, select the quadrant and **Frequency of** in the Statistics panel, choose that upstream reference population, and click **Add Statistics**; repeat for each quadrant. Remove or clearly distinguish any unwanted default parent-frequency columns. Use **Freq. of Total** only when the requested denominator is all events in the sample. The table is live: statistics appear without a separate table-batching step and change when gates change.

6. **Retain review views and save.** Open **Reports** and drag populations from individual samples' hierarchies onto the canvas. Include plots showing each upstream gate on its parent and the `Singlets` Annexin/PI plot with all quadrants, identifying sample and control. Add the live table through the **Assets** properties panel. To repeat a page across samples, use **Batch Options**, choose the group, cadence and inclusion criteria, and click **View batch**; inspect that every intended sample is represented. A batch view can be saved as a new report to retain its sample selections. Reports remain live with gate changes. Save the native analysis using **File > Save As** (then **Save**) to the chosen analysis folder and retain its source FCS files and sample/gating specifications. A v10 workspace export omits tables, charts and reports; it cannot serve as the complete deliverable here.

## Interpret and hand off

For a quadrant `Q` with `Singlets` as parent:

```text
Freq. of Parent(Q) = 100 × Count(Q) / Count(Singlets)
Freq. of Total(Q)  = 100 × Count(Q) / Count(all events in that sample)
```

The latter includes the effect of every upstream exclusion. Percentages with different denominators cannot be compared as the same quantity. `Count` is the number of acquired events in the gated population, not an absolute cell concentration or a culture-wide cell yield.

Check that the four quadrants partition the intended analysis population: counts should account for its events and their percentages should total approximately 100% allowing for display rounding when the denominator is that population. A mismatch calls for inspection of the quadrant extents, hierarchy and selected statistics. If the denominator has no events, the percentage is undefined; report that sample as not quantifiable. A zero quadrant count with a nonzero denominator can be a valid zero observation. A blank table cell is not evidence of zero: verify that the population exists on that sample and that its data loaded.

Keep the stain-status labels unless the supplied assay specification supports biological interpretation. Apply any requested combination, such as a sum of specified quadrants, only with its stated membership and common denominator; retain the individual quadrant results. Preserve biological replicate identity and the supplied low-event acceptance rules; this workflow does not itself estimate biological uncertainty or establish a death mechanism.

Hand off the saved native analysis, the live sample-level table and report locations within it, the retained FCS locations, and a concise record of the channel map, compensation, gate/control definitions, denominator and sample-specific exceptions. This path delivers the live table and saved analysis; it does not specify a CSV-export procedure.

For interface lookup use the official [v11 gating guide](https://www.flowjo.com/docs/flowjo11/graphs-and-gating/primary-plot-2), [table statistics controls](https://www.flowjo.com/docs/flowjo11/tables-2/table-statistics-properties-panel-2), and [statistic definitions](https://www.flowjo.com/docs/flowjo11/tables-2/definitions-statistics-2).
