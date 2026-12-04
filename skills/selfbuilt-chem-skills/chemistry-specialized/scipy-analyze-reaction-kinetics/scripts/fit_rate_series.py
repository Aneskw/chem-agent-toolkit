"""Fit prepared rate series on raw or dimensionless log-log scales; save labeled results."""
import argparse
import csv
from importlib.metadata import version
import json
import math
from pathlib import Path


def analyze(rows, mode, factor_name, factor_unit, rate_unit, confidence=.95):
    import numpy as np
    from scipy.stats import linregress, t
    if mode not in ('order','linear') or not 0 < confidence < 1:
        raise ValueError('choose order/linear and a confidence level inside (0,1)')
    if not all(str(v).strip() for v in [factor_name,factor_unit,rate_unit]):
        raise ValueError('factor name and both units are required')
    groups={};seen=set()
    for row in rows:
        key=(str(row['series']).strip(),str(row['sample_id']).strip())
        if not all(key) or key in seen:
            raise ValueError('require nonempty series and unique sample_id within each series')
        seen.add(key)
        factor,rate=float(row['factor']),float(row['rate'])
        if not math.isfinite(factor) or not math.isfinite(rate) or factor<0:
            raise ValueError('require finite values and nonnegative factors')
        if mode=='order' and (factor<=0 or rate<=0):
            raise ValueError('log-log order requires positive factors and rates; no clipping or deletion')
        groups.setdefault(key[0],[]).append((key[1],factor,rate))
    if not groups:raise ValueError('no rate observations')
    summaries=[];points=[]
    for group,data in groups.items():
        if len(data)<3:raise ValueError(group+': need at least three observations for inference')
        factor=np.array([r[1] for r in data]);rate=np.array([r[2] for r in data])
        if np.ptp(factor)==0:raise ValueError(group+': factor must vary')
        if mode=='order':
            # Differences of logs avoid overflow in ratios with extreme finite values.
            x=np.log(factor)-np.log(factor[0]);y=np.log(rate)-np.log(rate[0])
        else:x,y=factor,rate
        fit=linregress(x,y);predicted=fit.intercept+fit.slope*x
        flat=np.ptp(y)==0
        critical=t.ppf((1+confidence)/2,len(x)-2)
        summary=dict(series=group,mode=mode,n=len(x),residual_df=len(x)-2,
                     factor_name=factor_name,factor_unit=factor_unit,rate_unit=rate_unit,
                     slope_unit='dimensionless' if mode=='order' else rate_unit+'/('+factor_unit+')',
                     slope=float(fit.slope),intercept=float(fit.intercept),
                     slope_stderr=None if flat else float(fit.stderr),
                     intercept_stderr=None if flat else float(fit.intercept_stderr),
                     r_squared=None if flat else float(fit.rvalue**2),
                     p_slope_zero=None if flat else float(fit.pvalue),confidence=confidence,
                     slope_ci_low=None if flat else float(fit.slope-critical*fit.stderr),
                     slope_ci_high=None if flat else float(fit.slope+critical*fit.stderr),
                     factor_reference=float(factor[0]) if mode=='order' else None,
                     rate_reference=float(rate[0]) if mode=='order' else None,
                     status='constant_response_descriptive' if flat else 'fitted')
        undefined=[k for k,v in summary.items() if isinstance(v,float) and not math.isfinite(v)]
        if undefined:
            for k in undefined:summary[k]=None
            summary['status']='undefined_statistics'
        summaries.append(summary)
        for (sid,f,r),xi,yi,fi in zip(data,x,y,predicted):
            points.append(dict(series=group,sample_id=sid,factor=f,rate=r,
                               x=float(xi),y=float(yi),fitted_y=float(fi),residual_y=float(yi-fi)))
    return summaries,points


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input',type=Path,help='CSV: sample_id,series,factor,rate')
    parser.add_argument('--mode',choices=['order','linear'],required=True)
    parser.add_argument('--factor-name',required=True)
    parser.add_argument('--factor-unit',required=True)
    parser.add_argument('--rate-unit',required=True)
    parser.add_argument('--confidence',type=float,default=.95)
    parser.add_argument('--output',type=Path,required=True,help='new output directory')
    args=parser.parse_args()
    if args.output.exists():parser.error('output directory exists; choose a new path')
    try:
        with args.input.open(encoding='utf-8-sig',newline='') as stream:
            rows=list(csv.DictReader(stream))
        summaries,points=analyze(rows,args.mode,args.factor_name,args.factor_unit,args.rate_unit,args.confidence)
        args.output.mkdir(parents=True,exist_ok=False)
        for name,records in [('summary.csv',summaries),('points.csv',points)]:
            with (args.output/name).open('w',encoding='utf-8',newline='') as stream:
                writer=csv.DictWriter(stream,fieldnames=list(records[0]));writer.writeheader();writer.writerows(records)
        payload={'scipy_version':version('scipy'),'model':'ordinary free-intercept least squares',
                 'summaries':summaries,'limitations':'Conditional regression uncertainty; no factor/rate measurement-error propagation or mechanistic identification.'}
        (args.output/'results.json').write_text(json.dumps(payload,indent=2,allow_nan=False)+'\n',encoding='utf-8')
    except (ValueError,KeyError,OSError) as error:
        parser.error(str(error))
    print(json.dumps({'series':len(summaries),'points':len(points),'output':str(args.output)}))


if __name__=='__main__':main()
