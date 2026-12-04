"""Summarize Gaussian log observations; does not certify stationary points or energy compatibility."""
import argparse
import csv
import json
from pathlib import Path
import re

NUMBER = r'[-+]?(?:\d+(?:\.\d*)?|\.\d+)(?:[DdEe][-+]?\d+)?'


def number(text):
    return float(text.replace('D', 'E').replace('d', 'e'))


def summarize(text, source):
    terminator = re.compile(r'^.*?(?:Normal termination of Gaussian|Error termination)[^\n]*',re.M)
    chunks, start = [], 0
    for match in terminator.finditer(text):
        chunks.append(text[start:match.end()]);start=match.end()
    if text[start:].strip():
        chunks.append(text[start:])
    if not chunks:
        chunks=[text]
    rows=[]
    for index, chunk in enumerate(chunks,1):
        scf=re.findall(r'SCF Done:\s+E\([^\n]*?\)\s*=\s*('+NUMBER+')',chunk)
        gibbs=re.findall(r'Thermal correction to Gibbs Free Energy\s*=\s*('+NUMBER+')',chunk)
        enthalpy=re.findall(r'Thermal correction to Enthalpy\s*=\s*('+NUMBER+')',chunk)
        frequencies=[]
        for line in re.findall(r'Frequencies --([^\n]*)',chunk):
            frequencies.extend(number(v) for v in re.findall(NUMBER,line))
        completed='Normal termination of Gaussian' in chunk
        failed='Error termination' in chunk
        multi_thermo=len(gibbs)>1
        rows.append(dict(source=source,segment=index,
            termination='error' if failed else 'normal' if completed else 'incomplete',
            optimization_completed=bool(re.search(r'Optimization completed|Stationary point found',chunk)),
            scf_records=len(scf),last_scf_hartree=number(scf[-1]) if scf else None,
            gibbs_correction_hartree=number(gibbs[-1]) if len(gibbs)==1 else None,
            enthalpy_correction_hartree=number(enthalpy[-1]) if len(enthalpy)==1 else None,
            printed_frequency_count=None if multi_thermo else len(frequencies),
            printed_imaginary_count=None if multi_thermo or not frequencies else sum(v<0 for v in frequencies),
            multiple_thermochemistry_blocks=multi_thermo,
            interpretation='observations_only; inspect method, modes and job identity'))
    return rows


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('logs',nargs='+',type=Path)
    parser.add_argument('--output',type=Path,required=True,help='new CSV path with companion JSON')
    args=parser.parse_args()
    if args.output.suffix.lower()!='.csv':
        parser.error('--output must end in .csv')
    meta=args.output.with_suffix('.json')
    if args.output.exists() or meta.exists():
        parser.error('output exists; choose a new path')
    try:
        rows=[]
        for p in args.logs:
            rows.extend(summarize(p.read_text(encoding='utf-8',errors='replace'),str(p.resolve())))
        args.output.parent.mkdir(parents=True,exist_ok=True)
        with args.output.open('w',newline='',encoding='utf-8') as stream:
            writer=csv.DictWriter(stream,fieldnames=list(rows[0]));writer.writeheader();writer.writerows(rows)
        meta.write_text(json.dumps({'segments':rows,'units':'energies in hartree; frequency sign only',
            'limitations':'No automatic energy assembly, post-SCF energy extraction, mode assignment, completeness or model validation.'},indent=2,allow_nan=False)+'\n',encoding='utf-8')
    except (OSError,ValueError) as error:
        parser.error(str(error))
    print(json.dumps({'segments':len(rows),'csv':str(args.output)}))


if __name__=='__main__':
    main()
