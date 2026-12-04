# Fit a measured spectrum

Use after defining `Sys` and `Exp` from the main skill, replacing example values with the supplied model and measured settings. The normal path fits one real field-swept trace. Keep paired spectrometer files together: for example, Bruker BES3T uses `.DTA` and `.DSC`. [eprload](https://easyspin.org/easyspin/documentation/eprload.html) returns axis, data and parameter metadata; it can also return multidimensional or complex data. Select the intended trace and detection channel explicitly before proceeding, rather than flattening a dataset or silently dropping its imaginary component. Plain-text spectra can instead be loaded with MATLAB file-reading functions into the same axis/data contract.

## Load and align

The code below assumes a one-dimensional trace whose axis has been confirmed from acquisition metadata to be **Gauss**. Change the conversion to 1 for mT or 1000 for T. Inspect the metadata/source file for units and acquisition settings; do not guess them from the numerical range. `eprload` output axes are not universally mT.

```matlab
[x,y,params] = eprload('sample.DTA');
assert(isvector(x) && isvector(y) && isreal(y), ...
  'Select one real field-swept trace and its matching field axis first.');
xRaw = x; yRaw = y;                   % retain the imported data
fieldTo_mT = 0.1;                     % ONLY for a verified Gauss axis
x = x(:)*fieldTo_mT;
y = y(:);
assert(numel(x)==numel(y) && numel(x)>1);
assert(all(isfinite(x)) && all(isfinite(y)));
[x,order] = sort(x); y = y(order);
assert(all(diff(x)>0),'Resolve duplicate field coordinates before fitting.');

% pepper creates an equally spaced field axis. Align measured samples to it.
Bfit = linspace(x(1),x(end),numel(x)).';
data = interp1(x,y,Bfit,'linear');
ExpFit = Exp;
if isfield(ExpFit,'CenterSweep'), ExpFit = rmfield(ExpFit,'CenterSweep'); end
ExpFit.Range = [Bfit(1) Bfit(end)];
ExpFit.nPoints = numel(data);
```

Sorting carries intensities with their coordinates. Linear interpolation is alignment glue for nonuniform sampling, not smoothing or a new spectral model; it stays inside the measured interval and retains the original arrays. Check that the acquisition samples resolve the features being fitted; interpolation cannot recover missing resolution. On an already uniform axis, direct use of its sorted intensities avoids resampling.

Confirm `ExpFit.mwFreq`, temperature, harmonic, modulation convention and microwave mode against the measurement. Do not fit a frequency or field-unit error by changing g values. Leave the experimental amplitude unchanged for the shape-fitting path below: `esfit` applies an explicit least-squares scale. Acquisition-dependent normalization requires instrument-specific metadata; it is not a concentration calibration.

## Fit selected parameters

These example variations fit g and residual broadening in the main skill's model, holding A, D and g strain fixed. Replace the ranges with justified choices; omitted fields are fixed. Use a constrained method when the search must remain inside those ranges. EasySpin's default simplex and its Levenberg–Marquardt method are unconstrained.

```matlab
Sys0 = Sys;
varySys = struct;
varySys.g = [0.02 0.02 0.02];
varySys.HStrain = [10 10 10];          % MHz; example bounds stay positive
FitOpt = struct;
FitOpt.Method = 'swarm fcn';           % constrained search, direct spectra
FitOpt.AutoScale = 'lsq';
FitOpt.BaseLine = [];                 % no extra fitted baseline
FitOpt.x = Bfit;                      % plotting only, not axis alignment
fit = esfit(data,@pepper,{Sys0,ExpFit},{varySys},FitOpt);

SysFit = fit.argsfit{1};
plot(Bfit,data,'k',Bfit,fit.fit(:),'r');
xlabel('Magnetic field (mT)'); ylabel('Signal (experimental units)');
legend('Measured','Fitted');
figure; plot(Bfit,fit.residuals(:)); xlabel('Magnetic field (mT)');
save('epr-fit.mat','Sys0','SysFit','ExpFit','varySys','FitOpt', ...
  'xRaw','yRaw','params','fieldTo_mT','Bfit','data','fit');
writematrix([Bfit data fit.fit(:) fit.residuals(:)],'epr-fit.csv');
% CSV: field/mT, aligned measured signal, fitted signal, residual
```

One output runs `esfit` without its GUI. Calling it without an output opens the interactive fitter; export its result to the workspace to retain the fit. See the installed [esfit reference](https://easyspin.org/easyspin/documentation/esfit.html) for method controls.

## Decide what the fit supports

- Inspect `fit.argsfit` for fitted input structures and `fit.pfit`/`fit.pnames` for the varied parameters. `fit.fit` is the scaled fit and `fit.scale` records scaling. In this release `fit.fitraw = fit.fit / fit.scale`; if a fitted baseline is enabled, that field still contains the baseline divided by the scale. Do not interpret it as a baseline-free physical simulation. The supplied example disables baseline fitting.
- Examine residual structure as well as `fit.rmsd`. A low residual for one starting model does not establish a unique assignment. Compare justified starting values/ranges when competing solutions matter; parameters repeatedly reaching search limits require reassessment.
- If an acquisition baseline remains, choose `FitOpt.BaseLine` deliberately (0–3 for polynomial order, `[]` for none) and retain the returned baseline. Do not let a flexible baseline erase unexplained spectral features. Integrated residuals (`'int'`) can help resolved-line spectra but require a sound baseline.
- When uncertainty calculation succeeds, inspect `fit.pstd`, `fit.ci95` and `fit.corr`. These describe the fitted model and data, not uncertainty in chemical identity or omitted physics. Missing or ill-conditioned uncertainty estimates and insensitivity to a parameter limit the claim.

Neither automatic amplitude scaling nor the fitted spectrum supplies absolute spin concentration. Retain measured metadata, preprocessing, model, search ranges, settings and residuals alongside reported parameters.