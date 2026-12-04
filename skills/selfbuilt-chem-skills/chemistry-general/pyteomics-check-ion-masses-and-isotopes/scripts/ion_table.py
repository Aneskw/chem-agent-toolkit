"""Calculate complete-cation masses or natural-abundance isotopologue sticks."""
import argparse
import csv
from importlib.metadata import version
import json
import math
from pathlib import Path
import re


def ion_mz(composition, charge, mass):
    """The formula already includes all adduct/proton atoms; only remove electrons."""
    atomic_mass = mass.calculate_mass(composition=composition, charge=0)
    return (atomic_mass - charge * mass.nist_mass['e*'][0][0]) / charge


def calculate(formula, charge, mode, isotope_threshold, overall_threshold, observed=None):
    from pyteomics import mass
    if type(charge) is not int or charge < 1:
        raise ValueError('charge must be a positive integer')
    if not re.fullmatch(r'(?:[A-Z][a-z]?(?:\[\d+\])?\d*)+', formula):
        raise ValueError('use a complete elemental ion formula, without adduct expressions or charge suffixes')
    if not math.isfinite(isotope_threshold) or not 0 < isotope_threshold <= 1:
        raise ValueError('isotope threshold must be finite and in (0, 1]')
    if not math.isfinite(overall_threshold) or not 0 <= overall_threshold < 1:
        raise ValueError('overall threshold must be finite and in [0, 1)')
    if observed is not None and (not math.isfinite(observed) or observed <= 0):
        raise ValueError('observed m/z must be finite and positive')
    if mode not in ('exact', 'distribution'):
        raise ValueError('mode must be exact or distribution')
    if mode == 'distribution' and ('[' in formula or observed is not None):
        raise ValueError('distribution requires an unlabelled formula and does not perform peak matching')
    composition = mass.Composition(formula=formula)
    if not any(composition.values()):
        raise ValueError('formula must contain atoms')
    metadata = dict(pyteomics_version=version('pyteomics'), mass_table='bundled nist_mass',
                    formula=formula, positive_charge=charge, mode=mode,
                    formula_convention='complete ion atom inventory; electron mass removed per charge')
    if mode == 'exact':
        mz = ion_mz(composition, charge, mass)
        rows = [dict(isotopes=json.dumps(dict(composition), sort_keys=True), mz=mz,
                     observed_mz=observed,
                     signed_error_ppm=None if observed is None else 1e6 * (observed - mz) / mz)]
    else:
        rows = [dict(isotopes=json.dumps(dict(state), sort_keys=True),
                     mz=ion_mz(state, charge, mass), probability=probability)
                for state, probability in mass.isotopologues(
                    composition=composition, report_abundance=True,
                    isotope_threshold=isotope_threshold, overall_threshold=overall_threshold)]
        if not rows:
            raise ValueError('no states retained; inspect formula and cutoffs')
        rows.sort(key=lambda x: x['mz'])
        largest = max(x['probability'] for x in rows)
        for row in rows:
            row['relative_stick_percent'] = 100 * row['probability'] / largest
        metadata.update(isotope_threshold=isotope_threshold, overall_threshold=overall_threshold,
                        retained_probability=sum(x['probability'] for x in rows), retained_states=len(rows))
    return rows, metadata


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('formula')
    parser.add_argument('--charge', type=int, required=True)
    parser.add_argument('--mode', choices=['exact', 'distribution'], required=True)
    parser.add_argument('--observed-mz', type=float)
    parser.add_argument('--isotope-threshold', type=float, default=5e-4)
    parser.add_argument('--overall-threshold', type=float, default=1e-8)
    parser.add_argument('--output', type=Path, required=True, help='CSV path; companion metadata uses .json')
    parser.add_argument('--force', action='store_true', help='allow replacement of both output files')
    args = parser.parse_args()
    output = args.output.resolve()
    metadata_path = output.with_suffix('.json')
    if output.suffix.lower() != '.csv':
        parser.error('--output must end with .csv')
    if not args.force and (output.exists() or metadata_path.exists()):
        parser.error('output exists; choose another path or explicitly use --force')
    try:
        rows, metadata = calculate(args.formula, args.charge, args.mode,
                                   args.isotope_threshold, args.overall_threshold, args.observed_mz)
        output.parent.mkdir(parents=True, exist_ok=True)
        with output.open('w', newline='', encoding='utf-8') as stream:
            writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
            writer.writeheader()
            writer.writerows(rows)
        metadata_path.write_text(json.dumps(metadata, indent=2, allow_nan=False) + '\n', encoding='utf-8')
    except (ValueError, KeyError, OSError) as error:
        parser.error(str(error))
    print(output)
    print(metadata_path)


if __name__ == '__main__':
    main()
