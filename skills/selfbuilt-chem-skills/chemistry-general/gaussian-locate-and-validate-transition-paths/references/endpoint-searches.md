# Endpoint-based transition-state searches

Read this when starting from atom-matched endpoints. These are complete **section layouts** with coordinate placeholders; replace every bracketed field with the supplied molecular data before execution. They use the same illustrative model as the main example. Replace it consistently with the selected model; settings and coordinate values are scientific inputs, not inferred from the file layout.

## QST2: endpoints only

Save as `ts.gjf`:
```text
%Mem=4GB
%NProcShared=4
%Chk=ts.chk
#p HF/6-31G(d) Opt=QST2 Freq

Reactant

<charge> <multiplicity>
<reactant: Element X Y Z, one line per atom>

Product

<same charge> <same multiplicity>
<product: Element X Y Z, identical atom order>

```

The second title follows the blank line terminating the first molecule specification. This is one Gaussian job with one route section and two title/molecule groups, not two Link1 jobs. Include all atoms of all fragments in each group. Gaussian constructs a TS starting estimate from the endpoints and searches for a first-order saddle.

## QST3: endpoints plus a TS estimate

Save as `ts.gjf`:
```text
%Mem=4GB
%NProcShared=4
%Chk=ts.chk
#p HF/6-31G(d) Opt=QST3 Freq

Reactant

<charge> <multiplicity>
<reactant: Element X Y Z, one line per atom>

Product

<same charge> <same multiplicity>
<product: Element X Y Z, identical atom order>

Transition-state estimate

<same charge> <same multiplicity>
<TS estimate: Element X Y Z, identical atom order>

```

The TS estimate is third, after the product. QST3 seeks the transition structure connecting the endpoints closest to that estimate. Keep atom identity fixed even among chemically equivalent atoms; independent atom sorting destroys correspondence. Use geometries with a chemically meaningful mapping and consistent fragment placement.

## Run and hand off

Run `g16 < ts.gjf > ts.log` from the persistent calculation directory. Do not combine `TS` with `QST2` or `QST3`. The common main-file checks apply: convergence, same-level frequencies, one appropriate imaginary mode, checkpoint preservation, both IRC branches and terminal-minimum characterization. The supplied endpoints guide the search; an optimized QST structure still needs connectivity verification.

These layouts use unconstrained molecule specifications. If the supplied problem explicitly includes `ModRedundant`, Gaussian requires a corresponding modification section after **each** molecule specification, before the next title. Contradictory frozen-atom choices between structures can produce unpredictable results. Consult the [Opt input specification](https://gaussian.com/opt/) for that conditional layout. Remove artificial search constraints and reconverge the candidate at the intended stationary point before applying ordinary full-space TS frequency and IRC interpretation.
