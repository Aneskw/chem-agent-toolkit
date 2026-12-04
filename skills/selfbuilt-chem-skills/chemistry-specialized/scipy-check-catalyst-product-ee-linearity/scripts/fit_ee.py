"""Fit product ee against measured catalyst ee and save labeled residuals."""
import argparse
import csv
from importlib.metadata import version
import json
import math
from pathlib import Path


def fit(rows, scale, confidence=0.95):
    import numpy as np
    from scipy import stats
    if not 0 < confidence < 1:
        raise ValueError('confidence must be between zero and one')
    if scale not in ('percent', 'fraction'):
        raise ValueError('scale must be percent or fraction')
    if len(rows) < 3:
        raise ValueError('at least three paired observations are needed for inference')
    ids = [r['sample_id'] for r in rows]
    if any(not str(i).strip() for i in ids) or len(set(ids)) != len(ids):
        raise ValueError('sample_id must be nonempty and unique per observation')
    x = np.array([float(r['catalyst_ee']) for r in rows])
    y = np.array([float(r['product_ee']) for r in rows])
    bound = 100 if scale == 'percent' else 1
    if not np.isfinite(x).all() or not np.isfinite(y).all():
        raise ValueError('resolve nonfinite measurements without breaking pairs')
    if (np.abs(x) > bound).any() or (np.abs(y) > bound).any():
        raise ValueError('ee exceeds the explicitly declared scale')
    if np.ptp(x) == 0:
        raise ValueError('catalyst ee must vary')
    result = stats.linregress(x, y)
    predicted = result.intercept + result.slope*x
    summary = dict(n=len(rows), residual_df=len(rows)-2, ee_scale=scale,
                   confidence=confidence, slope=float(result.slope), intercept=float(result.intercept),
                   r_squared=float(result.rvalue**2), slope_stderr=float(result.stderr),
                   intercept_stderr=float(result.intercept_stderr), p_slope_zero=float(result.pvalue),
                   scipy_version=version('scipy'))
    if np.ptp(y) == 0:
        # A rounded/constant response does not establish zero experimental uncertainty.
        for key in ['r_squared','slope_stderr','intercept_stderr','p_slope_zero']:
            summary[key] = float('nan')
    critical = stats.t.ppf((1+confidence)/2, len(rows)-2)
    for parameter in ['slope', 'intercept']:
        width = critical*summary[parameter+'_stderr']
        summary[parameter+'_ci'] = [summary[parameter]-width, summary[parameter]+width]
    summary['undefined_fields'] = [k for k,v in summary.items() if isinstance(v,float) and not math.isfinite(v)]
    for k in summary['undefined_fields']:
        summary[k] = None
    for k in ['slope_ci', 'intercept_ci']:
        summary[k] = [v if math.isfinite(v) else None for v in summary[k]]
    summary['status'] = 'undefined_inference' if summary['undefined_fields'] else 'fitted'
    output = [dict(sample_id=i,catalyst_ee=float(a),product_ee=float(b),
                   fitted_product_ee=float(c),residual=float(b-c)) for i,a,b,c in zip(ids,x,y,predicted)]
    return summary, output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input',type=Path,help='CSV: sample_id,catalyst_ee,product_ee')
    parser.add_argument('--scale',choices=['percent','fraction'],required=True)
    parser.add_argument('--confidence',type=float,default=.95)
    parser.add_argument('--output',type=Path,required=True,help='new output directory')
    args=parser.parse_args()
    try:
        with args.input.open(encoding='utf-8-sig',newline='') as stream:
            rows=list(csv.DictReader(stream))
        summary,points=fit(rows,args.scale,args.confidence)
        args.output.mkdir(parents=True,exist_ok=False)
        (args.output/'summary.json').write_text(json.dumps(summary,indent=2,allow_nan=False)+'\n',encoding='utf-8')
        with (args.output/'points.csv').open('w',encoding='utf-8',newline='') as stream:
            writer=csv.DictWriter(stream,fieldnames=list(points[0]));writer.writeheader();writer.writerows(points)
    except (ValueError,KeyError,OSError) as error:
        parser.error(str(error))
    print(json.dumps(summary,allow_nan=False))


if __name__=='__main__':
    main()
