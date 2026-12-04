"""Inspect or split XYZ ensembles without changing coordinates or comment lines."""
import argparse
import json
import math
from pathlib import Path
import re
import sys


def read_frames(path):
    lines = path.read_text(encoding='utf-8-sig').splitlines()
    frames, i, expected = [], 0, None
    while i < len(lines):
        if not lines[i].strip():
            i += 1
            continue
        n = int(lines[i].strip())
        end = i + n + 2
        if n <= 0 or end > len(lines):
            raise ValueError('invalid or incomplete XYZ block')
        elements = []
        for row in lines[i+2:end]:
            cells = row.split()
            if len(cells) != 4 or not re.fullmatch(r'[A-Z][a-z]?', cells[0]):
                raise ValueError('expected element and three XYZ coordinates')
            if not all(math.isfinite(float(v.replace('D', 'E').replace('d', 'e'))) for v in cells[1:]):
                raise ValueError('non-finite coordinate')
            elements.append(cells[0])
        if expected is not None and elements != expected:
            raise ValueError('atom sequence differs between frames')
        expected = elements
        frames.append('\n'.join(lines[i:end]) + '\n')
        i = end
    if not frames:
        raise ValueError('no XYZ frames')
    return frames


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='mode', required=True)
    plan = sub.add_parser('plan', help='choose K avoiding the CREST 3.0.2 first-quarter reduction')
    plan.add_argument('ensemble', type=Path)
    plan.add_argument('--desired', type=int, required=True)
    split = sub.add_parser('split')
    split.add_argument('ensemble', type=Path)
    split.add_argument('--output', type=Path, required=True, help='new directory')
    split.add_argument('--retained', type=Path)
    split.add_argument('--cluster-log', type=Path)
    args = parser.parse_args()
    try:
        frames = read_frames(args.ensemble)
        if args.mode == 'plan':
            if args.desired < 1:
                raise ValueError('desired cluster count must be positive')
            k = max(args.desired, (len(frames) + 99) // 100)
            print(json.dumps(dict(retained=len(frames), cluster_request=k)), file=sys.stderr)
            print(k)
            return
        if bool(args.retained) != bool(args.cluster_log):
            raise ValueError('--retained and --cluster-log must be supplied together')
        report = dict(source=str(args.ensemble.resolve()), exported=len(frames))
        if args.retained:
            retained = len(read_frames(args.retained))
            log = args.cluster_log.read_text(encoding='utf-8', errors='replace')
            match = re.search(r'Performing SVD for\s+(\d+) structures', log)
            if match:
                participating, mode = int(match.group(1)), 'PCA candidates'
            elif 'Taking all structures as representative' in log or 'Only one structure in ensemble!' in log:
                participating, mode = retained, 'pass-through, no PCA'
            else:
                raise ValueError('clustering outcome not identified; inspect the log')
            if not len(frames) <= participating <= retained:
                raise ValueError('inconsistent retained/participating/exported counts')
            report.update(retained=retained, participating=participating, mode=mode)
        args.output.mkdir(parents=True, exist_ok=False)
        for i, frame in enumerate(frames, 1):
            (args.output / f'conf-{i:03d}.xyz').write_text(frame, encoding='utf-8')
        (args.output / 'manifest.json').write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
        print(json.dumps(report))
    except (ValueError, OSError) as error:
        parser.error(str(error))


if __name__ == '__main__':
    main()
