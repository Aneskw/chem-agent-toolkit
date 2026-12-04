# Open-shell fragments and occupation choices

Read this when either fragment or the adduct is open-shell. ORCA 6.1.1 supports restricted and unrestricted mean-field EDA-NOCV. Choose the adduct reference and total multiplicity deliberately; fragment multiplicities do not uniquely determine the adduct spin state. Open-shell fragments have spin-up unpaired electrons by default. `FRAG1_SF TRUE` or `FRAG2_SF TRUE` flips the corresponding fragment's unpaired spin orientation; this does not substitute for choosing its multiplicity.

## Two radical fragments coupled to a singlet

This complete manual-based ethane example uses **two neutral doublet methyl fragments** with opposite unpaired spins, not triplet methyl fragments. Save as `ethane.inp` and run `orca ethane.inp > ethane.out` from its working directory. Read energies and plot densities with the common workflow in SKILL.md, replacing the basename by `ethane` and retaining both Alpha and Beta tables.

```text
! BP86 TZVP EDA
%EDA
  FRAG1 "BP86 TZVP"
  FRAG2 "BP86 TZVP"
  FRAG1_C 0
  FRAG1_M 2
  FRAG1_SF TRUE
  FRAG2_C 0
  FRAG2_M 2
end
* xyz 0 1
C   0.019664  -0.034069   0.009101
H   0.039672  -0.069395   1.109620
H   1.063205  -0.065727  -0.341092
H  -0.474230  -0.953693  -0.341621
C  -0.703210   1.217999  -0.497874
H  -0.723753   1.252869  -1.598316
H  -1.746567   1.250049  -0.147169
H  -0.208833   2.137544  -0.147653
*
%Frag
  Definition
    1 {0:3} end
    2 {4:7} end
  end
end
```

For other states, replace coordinates, method, memberships, charges, multiplicities and spin flips as a connected scientific choice. A singlet adduct need not have singlet fragments. Conversely, do not apply the radical spin flip to a closed-shell fragment merely because the adduct is a singlet.

## Degenerate fragment ground states

Partially occupied degenerate fragment orbitals can be oriented inconsistently with the intended bond. The manual identifies integer NOCV eigenvalues together with an inflated orbital energy as a symptom in such cases. Inspect occupations/orientations before treating that decomposition as a chemical channel assignment.

For this conditional route, first calculate the affected isolated fragment at its adduct geometry, selected charge/multiplicity and matching method/basis, preserving its atom order, and keep its `.gbw`. Use the ordinary ORCA single-point input/command pattern. Then pass that wavefunction through a fragment method file with `MOREAD`, `%moinp` and a source-supported orbital rotation. For example, this **method-file excerpt** shows the documented carbon triplet occupation swap; indices 2 and 4 apply only to that example, not arbitrary fragments:

```text
BP86 TZVPP MOREAD
%moinp "carbon.gbw"
%scf
  Rotate
    {2,4}
  end
end
```

Point `FRAG1_METHODFILE` (or fragment 2's equivalent) at that file, and match BP86/TZVPP in the adduct and other fragment. Orbital indices are zero-based. Select the swapped orbitals from the actual fragment occupations and spatial orientation; do not copy the example indices blindly. Keep the `.gbw` and method file accessible from the EDA working directory. Recheck the resulting occupations, density channels and energy sums.

Consult [ORCA manual section 5.35.4](https://www.faccts.de/docs/orca/6.1/manual/_static/pdf/orca.pdf) for the C/O orientation example. Use `FRAG1_SF` as specified by the keyword table in section 5.35.6; do not copy the inconsistent `FRAG1_FS` spelling in the later example. Routine fragments do not require this separate preliminary single point.