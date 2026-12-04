---
name: prism-fit-inhibitory-dose-response
description: Estimate relative IC50 and fit inhibitory concentration-response measurements in GraphPad Prism using
  a variable-slope four-parameter logistic model, from concentrations or log10 concentrations, for one or several
  compounds.
---

# Fit inhibitory concentration-response curves in Prism

Use this workflow for prepared responses that decrease with increasing inhibitor concentration and can be described by a symmetric sigmoid. It returns relative IC50, LogIC50, HillSlope, Top and Bottom, with parameter uncertainty and a saved analysis. Plate-reader processing, absolute IC50, standard-curve interpolation and biological efficacy conclusions require other workflows.

## Environment and inputs

Use licensed **GraphPad Prism 11.2.0** on Windows or Mac, with desktop GUI access. Obtain the installer through [Prism Updates](https://www.graphpad.com/updates) or the [official trial](https://www.graphpad.com/free-trial); installation and license activation are external prerequisites.

Supply:

- Positive inhibitor concentrations in one declared unit, or their **base-10 logarithms** with the original unit identified. Zero-dose controls cannot be logged; retain them separately as controls rather than assigning an artificial positive dose.
- Prepared response values, their units, and the background subtraction or normalization already applied. Assay conversion and normalization must be completed by the data provider before this workflow; percent scaling alone does not establish fixed plateaus.
- Compound/treatment labels and the experimental unit. Identify which observations are independent and which are technical replicates of the same unit.

Variable slope needs information across the transition. With only one or two concentrations giving intermediate responses (roughly 10–90%), the slope is poorly defined; consult a justified fixed-slope model rather than treating this four-parameter route as reliable. A fully normalized-response equation fixes Bottom=0 and Top=100 and is appropriate only when those reference values are known precisely. Neither fixed-slope nor fully normalized fitting is a complete branch of this skill. See [equation selection](https://www.graphpad.com/guides/prism/11/curve-fitting/reg_choosing_a_dr_equation.htm) when these conditions apply.

## Enter data and hand off the correct X values

Create an **XY** table. Put X values in the numeric X column and responses in Y dataset A; use datasets B, C, etc. for additional compounds or treatments. Keep datasets separate for independent fits. For replicate measurements, use Y replicate subcolumns rather than treating each replicate as a different compound.

This illustrative table uses invented responses solely to show the layout. Replace the concentrations, responses and labels with supplied data; these values are not experimental requirements or computed results.

| Concentration (uM) | X if entered as log10(concentration in uM) | A: response (%) | B: response (%) |
|---:|---:|---:|---:|
| 0.01 | -2 | 99 | 100 |
| 0.1 | -1 | 98 | 97 |
| 0.3 | -0.522879 | 90 | 95 |
| 1 | 0 | 72 | 88 |
| 3 | 0.477121 | 49 | 73 |
| 10 | 1 | 30 | 50 |
| 30 | 1.477121 | 17 | 28 |
| 100 | 2 | 10 | 14 |
| 1000 | 3 | 9 | 8 |

Choose one input path:

- **Already log10:** enter the second column as X and the response columns as Y. Do not log X again. Negative log values are valid when the original positive concentration is below one in the declared unit.
- **Concentrations:** enter the first column as X and responses as Y. Click **Analyze > Transform** (Transforms under data manipulations), select **Transform X values using X=log(X)**, and request **Create a new graph of the results**. Leave Y unchanged. Prism creates a transformed results table and graph. Start the following regression by clicking **Analyze from that transformed table or its graph**, not from the original concentration table.

For either path, graph the logarithmic X values with a **linear X axis**, labeled, for example, `log10(concentration in uM)`. Changing an axis to logarithmic does not transform the values used in regression. The [Prism log-transform guide](https://www.graphpad.com/guides/prism/11/user-guide/how_to_transform_data_to_logs_and_graph_the_results.htm) documents this handoff.
## Fit and inspect

1. From the table/graph with logarithmic X, click **Analyze > Nonlinear regression (curve fit)**. Select the response datasets to analyze. In **Dose-response curves - Inhibition**, choose **log(inhibitor) vs. response -- Variable slope**. Fit each compound separately; do not share parameters across datasets for this route.
2. Fit **Top, Bottom, LogIC50 and HillSlope** freely for the representative four-parameter analysis. If a supplied basal-response subtraction establishes a zero baseline, you may instead constrain **Bottom to the constant 0** in the parameter constraints; document that choice. Do not constrain Bottom merely because it improves the fit. Leave Top free, including for the illustrative percent responses.
3. On the **Method** tab, use **Least-squares** and **No weighting** for the representative case of approximately Gaussian residuals with similar absolute scatter across the curve. Use no automatic outlier removal. If supplied assay information calls for unequal weighting, select and record the justified weighting method before interpreting the fit; unweighted results do not establish validity for that case. Consult the [Method tab documentation](https://www.graphpad.com/guides/prism/11/curve-fitting/reg_method-tab.htm) rather than choosing weights to improve R-squared.
4. If replicate subcolumns are present, fit individual replicates only when their residuals are independent. For technical repeats from the same experimental unit, use the means rather than inflating the independent sample size. The Method tab offers fitting all replicates or means; keep that choice in the report.
5. On **Confidence**, request **95% parameter confidence intervals**, using asymmetrical **profile likelihood** intervals for this example. Record the interval method and level. These are parameter intervals, distinct from curve confidence bands. Click **OK** to fit and open the nonlinear-regression results and associated graph.

The [built-in equation](https://www.graphpad.com/guides/prism/11/curve-fitting/reg_dr_inhibit_variable.htm) is:

```text
Y = Bottom + (Top-Bottom) / (1 + 10^((LogIC50-X)*HillSlope))
```

Here X is log10 concentration. For a decreasing response with Top greater than Bottom, HillSlope is negative; -1 is the standard slope and -2 is steeper. Top and Bottom have the Y units. **Relative IC50** is the concentration at `(Top+Bottom)/2`, not necessarily a response of 50. Prism reports both LogIC50 and IC50; `IC50 = 10^LogIC50` in the concentration unit used before logging. Changing that unit shifts LogIC50 and changes the numerical IC50 accordingly.

Before using parameters:

- Read the messages above the results. **Not converged**, **Ambiguous**, **Hit constraint**, or other error messages require investigation. Recheck X representation, equation, constraints and data coverage before refitting. Do not report an unresolved fit as a determined IC50.
- Inspect whether the curve follows the points and whether fitted plateaus and the midpoint are supported by the measured range. An implausible plateau, positive inhibitory slope or midpoint outside the sampled range calls for checking inputs and whether these data define this model. High R-squared does not establish scientifically sensible parameters. Additional concentrations may be needed; constraints must have an experimental basis.
- Read parameter confidence intervals. Wide intervals indicate weak determination; **very wide**, **infinity**, **unstable**, or **???** limits are not precise estimates. Preserve these outcomes in the report rather than replacing them with invented bounds or a point estimate alone. See [confidence-interval meanings](https://www.graphpad.com/guides/prism/11/curve-fitting/reg_standard_errors_and_confidence.htm) and the [fit interpretation checklist](https://www.graphpad.com/guides/prism/11/curve-fitting/reg_interpreting_results_nonlinear.htm) for unresolved results.

## Save and deliver

Save the **Prism project** to the requested output folder; it preserves data, analyses and graphs. From the nonlinear-regression results table, use the toolbar **Export** button to export the parameter/results tables as **CSV or TXT**. Export relevant results tabs separately when needed, including uncertainty and fit messages. A graph export is an image and does not replace the numerical results or project.

Include dataset labels and a concise report of concentration/Y units, preprocessing, equation, constraints, weighting, replicate handling, interval method/level and unresolved fit messages. Distinguish original and transformed X tables in the saved project. Report each compound's IC50, LogIC50, HillSlope, Top and Bottom with available intervals; identify results that could not be determined reliably.

Choose export settings explicitly: a period decimal separator yields comma-delimited CSV, while a comma decimal separator yields semicolon-delimited CSV; TXT uses tabs. CSV/TXT flatten Prism's X/Y/subcolumn structure and lose special title characters, so retain plain-text units and dataset labels in the report. See [table export](https://www.graphpad.com/guides/prism/11/user-guide/using_exporting_from_data_tables.htm) for these format choices.
## Alternative concentration input

The log-inhibitor equation requires logarithms of positive concentrations; a logarithmic graph axis does not transform the stored X values. When retaining positive concentrations in their original units, choose Prism's corresponding **[Inhibitor] vs. response -- Variable slope (four parameters)** equation instead, and keep the reported IC50 in those units. Do not feed concentration values to the log-input equation. Retain zero-dose vehicle controls separately when using logarithms; do not manufacture a positive dose to represent zero.
