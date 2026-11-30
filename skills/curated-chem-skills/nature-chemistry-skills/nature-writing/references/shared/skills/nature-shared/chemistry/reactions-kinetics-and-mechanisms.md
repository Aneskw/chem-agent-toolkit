# Reactions, Kinetics, and Mechanisms

Use this module for synthesis, catalysis, reaction optimization, kinetic analysis,
intermediates, pathways, and mechanistic claims.

## Reaction record

Preserve substrates, stoichiometry, catalyst/ligand/additive loading, solvent,
concentration, order and rate of addition, vessel, mixing, atmosphere, pressure,
temperature profile, irradiation or electrical input, time, quench, work-up,
purification, scale, and batch identity.

Report distinct quantities distinctly:

- conversion;
- isolated, assay, spectroscopic, or chromatographic yield;
- selectivity and its denominator;
- regio-, chemo-, diastereo-, or enantioselectivity;
- mass or elemental balance;
- catalyst productivity, turnover number, or turnover frequency and its basis.

Do not infer mass balance from conversion and desired-product yield alone.

## Kinetic design

1. Define the measured rate, time window, and concentration/activity basis.
2. Establish whether the chosen interval reflects initial, steady-state, or
   deactivating behavior.
3. Test mixing, heat transfer, gas–liquid transfer, light penetration, electrode
   transport, adsorption, induction, catalyst activation, and product inhibition
   where relevant.
4. Report temperature control, sampling disturbance, analytical calibration,
   replicates, fit model, residuals, uncertainty, and excluded points.
5. Distinguish empirical rate orders from elementary-step molecularity.
6. For activation parameters, state the temperature range, model, standard state,
   and confidence/uncertainty.

## Mechanistic evidence ladder

| Evidence | Supports | Main limitation |
|---|---|---|
| Product distribution and condition dependence | Pathway constraints | Often compatible with multiple pathways |
| Rate law, saturation, inhibition, activation parameters | Kinetic model and rate-limiting regimes | Transport, speciation, and parameter correlation can mimic behavior |
| Isotope effects and labeling | Bond involvement or atom provenance | Exchange, equilibrium isotope effects, and branching require controls |
| Intermediate observation | Species presence under measurement conditions | Presence does not prove productive participation |
| Trapping/crossover/stereochemical probes | Radicality, intramolecularity, or pathway constraints | Probe perturbation and parallel pathways remain possible |
| Stoichiometric/reactivity rescue experiments | Chemical competence | Competence is not necessarily kinetic relevance |
| Operando/in situ measurements | State under working conditions | Assignment, sensitivity, and spatial/temporal averaging matter |
| Computation | Energetic and structural plausibility | Results depend on model chemistry, state, environment, and conformational coverage |

## Rival-mechanism test

Maintain at least one credible alternative until discriminating evidence is
available:

```text
observation | mechanism A prediction | mechanism B prediction
discriminating experiment | confounder | result | bounded conclusion
```

Use “proposed”, “consistent with”, or “supports” unless productive relevance and
key alternatives have been tested. A trapping result, Hammett correlation,
computed barrier, or observed intermediate alone is not definitive proof.

## Control set

Select controls relevant to the system: no catalyst/reagent/light/current,
component omission, dark/open-circuit, radical probe with perturbation control,
authentic standard/spike, time-zero, poisoning or filtration with adsorption
control, independently prepared intermediate, crossover, isotope scrambling,
mass-transfer variation, and repeated batches.
