---
name: prism-compare-independent-group-means
description: Compare a prepared quantitative endpoint across independent treatment groups in GraphPad Prism using
  ordinary one-way ANOVA, with optional control or all-pairs comparisons, from raw observations or summary statistics.
---

# Compare independent treatment-group means in Prism

## Environment and inputs

Use **GraphPad Prism 11.2.0** on Windows or Mac with an activated license or trial and access to its GUI. Obtain the installer through the official [updates page](https://www.graphpad.com/updates) or [trial entrypoint](https://www.graphpad.com/free-trial).

This workflow compares arithmetic means of three or more groups defined by one factor. It assumes independent observations, Gaussian populations and equal population variances. Repeated measurements on the same subject, matched treatment sets from the same experimental run, factorial designs and analyses requiring unequal variances need a different analysis.

Supply the following before entering data:

| Input | Required meaning |
| --- | --- |
| Endpoint | Prepared numeric measurement in the same units and on the same scale for every group |
| Experimental unit | The independently assigned subject or sample represented by each observation |
| Group labels | Treatment identity, including the control label when applicable |
| Data | Individual observations, or each group's mean, SD **or** SEM, and n |
| Comparison goal | Overall test only, each treatment versus a control, or all pairs |
| Analysis levels | Planned significance threshold and confidence level; the example uses 0.05 and 95% |

Assay calibration, background subtraction and other endpoint preparation occur before this workflow. Do not count repeated readings of one experimental unit as independent subjects. Choose the comparison family from the experimental plan before inspecting differences.

## Enter one endpoint

The following values are illustrative inputs, not experimental findings. Replace labels, units and numbers with the supplied data.

**Raw observations:** choose **New Table & Graph > Column**, with replicate values stacked into columns. Enter:

| Control | Treatment A | Treatment B |
| --- | --- | --- |
| 10 | 14 | 10 |
| 12 | 16 | 13 |
| 14 | 18 | 16 |

Each column is a group; row alignment does not imply matching. Unequal group sizes are allowed: leave unused cells blank rather than filling them with zeros.

**Summary statistics:** instead create a **Grouped** table configured for means, SD or SEM, and n. Put all groups on **one row**, with a separate dataset for each group and its appropriate subcolumns. For example, summaries corresponding to the illustrative data above are:

| Dataset | Mean | SD | n |
| --- | --- | --- | --- |
| Control | 12 | 2 | 3 |
| Treatment A | 16 | 2 | 3 |
| Treatment B | 13 | 3 | 3 |

These rows describe the datasets to enter; they are not three rows of the Prism table. Select SD when the supplied spread is SD, or SEM when it is SEM. Do not enter group means as replicate observations or infer missing n. Summary entry supports ordinary ANOVA but cannot recover individual observations for distribution checks.

## Run ANOVA and select comparisons

From the populated data table, click **Analyze** and choose **One-way ANOVA**. On **Experimental Design**, select **no matching**, **Normal (Gaussian)** and the assumption of **equal variances**. Confirm that the selected groups are the intended groups for this endpoint.

On **Multiple Comparisons**, choose the planned mode:

| Goal | Multiple Comparisons choice | Options choice |
| --- | --- | --- |
| Overall test only | No multiple comparisons | No follow-up test |
| Each treatment versus control | Compare each column mean with the control column mean; select the actual control | Correct for multiple comparisons using statistical hypothesis testing; **Dunnett's** |
| Every pair | Compare each column mean with every other mean | Correct for multiple comparisons using statistical hypothesis testing; **Tukey** |

For the two follow-up modes, request **multiplicity adjusted P values** and use the planned confidence/significance levels on **Options**. In this example, use 95% confidence and alpha 0.05. Confirm the displayed comparison direction before interpreting signed mean differences; the swap-direction option reverses their signs.

Click **OK** to calculate. Open the linked ANOVA results and, when requested, the multiple-comparisons results. For the example control-comparison route, inspect Control versus Treatment A and Control versus Treatment B. For the all-pairs route, also inspect Treatment A versus Treatment B.

## Interpret and retain results

Read the **F statistic, degrees of freedom and overall P value** in the ANOVA results. A small overall P value supports a difference somewhere among population means; it does not identify which pairs differ. A large P value does not establish equality.

For follow-up comparisons, report the labeled mean difference, confidence interval and multiplicity adjusted P value from the chosen family. Keep differences in endpoint units and interpret their size alongside statistical significance. Preserve a reported inequality such as Dunnett's **P < 0.0001** rather than converting it to an exact value. In overall-only mode, absence of a multiple-comparisons table is expected.

With raw observations, inspect the group values and the reported variance diagnostics. The Brown-Forsythe variance-test P value addresses equal variances, not equal means. Its result and knowledge of the experiment inform whether the equal-variance assumption is defensible. If it is not, reassess the analysis instead of presenting this ordinary ANOVA as valid. Summary statistics do not permit the same inspection of individual observations; record that limitation. Treat an analysis error or a missing expected result table as an unresolved calculation, not a nonsignificant result.

Choose an output directory and **Save As** a native Prism project there to retain data, analyses and graphs together. From each relevant **results table**, click **Export** and save, for example:

- `anova.txt`: overall test and relevant diagnostic results.
- `multiple-comparisons.txt`: requested pairwise results; omit for overall-only mode.

Use TXT for tab-delimited values or CSV for spreadsheet handoff, including titles. Explicitly choose excluded-value handling and decimal separator. CSV with a period decimal separator uses commas between columns; with a comma decimal separator, it uses semicolons. TXT/CSV flatten table structure and may lose special characters in labels, so carry units and clear group names in the handoff. Exporting a graph creates a picture and does not preserve numerical results.

Accompany the files with the experimental-unit definition, units, n per group, raw/summary input mode, SD/SEM designation when applicable, ANOVA assumptions, comparison family/control, correction, confidence level and alpha.

For dialog details, consult the [Prism 11 data-entry guide](https://www.graphpad.com/guides/prism/11/statistics/stat_howto_1wayanova.htm), [comparison options](https://www.graphpad.com/guides/prism/11/statistics/stat_options_tab_1wayanova.htm) or [table-export guide](https://www.graphpad.com/guides/prism/11/user-guide/using_exporting_from_data_tables.htm) when needed.

For a requested control-comparison result missing from the main ANOVA sheet, open the separate **Multiple Comparisons** results tab before assuming it was not computed. Ordinary Dunnett and Dunnett T3 are different procedures; do not substitute between them to bypass an unavailable setting.
