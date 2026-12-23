#!/usr/bin/env python3
"""Analyse blind case-competition benchmark ratings (stdlib only)."""
import argparse, csv, statistics, json, random
from pathlib import Path

WEIGHTS = [10,15,15,15,10,10,10,5,5,5]
DEDUCTION_FIELDS = [
    'deduction_fabricated_source','deduction_cutoff','deduction_calculation',
    'deduction_invented_rule','deduction_safety_ethics','deduction_provenance'
]

def num(v, default=0.0):
    if v is None or str(v).strip()=='': return default
    return float(v)

def weighted_score(row):
    ratings=[]
    for i,w in enumerate(WEIGHTS,1):
        r=num(row.get(f'dim_{i:02d}'), None)
        if r is None: return None
        if r < 0 or r > 4 or int(r) != r: raise ValueError(f"dimension {i} must be integer 0-4")
        ratings.append(w*r/4.0)
    raw=sum(ratings)
    deductions=sum(num(row.get(k),0) for k in DEDUCTION_FIELDS)
    return raw, max(0.0,raw-deductions), deductions

def percentile(vals, p):
    vals=sorted(vals)
    if not vals: return None
    pos=(len(vals)-1)*p
    lo=int(pos); hi=min(lo+1,len(vals)-1); frac=pos-lo
    return vals[lo]*(1-frac)+vals[hi]*frac

def bootstrap_ci(values, reps=10000, seed=7):
    if not values: return (None,None)
    if len(values)==1: return (values[0],values[0])
    rng=random.Random(seed); means=[]; n=len(values)
    for _ in range(reps):
        means.append(statistics.mean(values[rng.randrange(n)] for __ in range(n)))
    return percentile(means,.025), percentile(means,.975)

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--ratings',required=True)
    ap.add_argument('--out',required=True)
    args=ap.parse_args()
    rows=list(csv.DictReader(open(args.ratings,newline='',encoding='utf-8-sig')))
    scored=[]
    for row in rows:
        result=weighted_score(row)
        if result is None: continue
        raw,net,ded=result
        scored.append({**row,'raw_score':raw,'net_score':net,'deductions':ded})
    if not scored: raise SystemExit('No complete rating rows. Fill dim_01..dim_10 with integers 0–4.')
    # Average evaluator scores for each blind output.
    by_output={}
    for r in scored: by_output.setdefault((r['case_id'],r['blind_id']),[]).append(r)
    output_scores=[]
    for (case,bid),rs in by_output.items():
        output_scores.append({'case_id':case,'blind_id':bid,'raters':len(rs),
            'raw_score':statistics.mean(x['raw_score'] for x in rs),
            'net_score':statistics.mean(x['net_score'] for x in rs),
            'deductions':statistics.mean(x['deductions'] for x in rs)})
    # Need admin arm-key file alongside ratings to unblind after scoring is locked.
    key_path=Path(args.ratings).parent.parent/'admin'/'arm_key.csv'
    if not key_path.exists():
        key_path=Path(args.ratings).parent/'arm_key.csv'
    if not key_path.exists(): raise SystemExit('Admin arm_key.csv not found. Keep it private; place under replication_kit/admin/.')
    with key_path.open(newline='',encoding='utf-8-sig') as f: keys={(x['case_id'],x['blind_id']):x['arm'] for x in csv.DictReader(f)}
    for x in output_scores: x['arm']=keys.get((x['case_id'],x['blind_id']),'UNKNOWN')
    out=Path(args.out); out.mkdir(parents=True,exist_ok=True)
    with (out/'output_scores.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=['case_id','blind_id','arm','raters','raw_score','net_score','deductions']); w.writeheader(); w.writerows(output_scores)
    # Arm summaries.
    arms={a:[x['net_score'] for x in output_scores if x['arm']==a] for a in 'ABC'}
    summary=[]
    for a,vals in arms.items():
        if vals: summary.append({'arm':a,'outputs_scored':len(vals),'mean_net':statistics.mean(vals),'median_net':statistics.median(vals),'min_net':min(vals),'max_net':max(vals)})
    with (out/'arm_summary.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=['arm','outputs_scored','mean_net','median_net','min_net','max_net']); w.writeheader(); w.writerows(summary)
    # Case/arm scores.
    case_arm={}
    for x in output_scores: case_arm[(x['case_id'],x['arm'])]=x['net_score']
    case_ids=sorted({x['case_id'] for x in output_scores})
    deltas={'B_minus_A':[],'C_minus_B':[],'C_minus_A':[]}
    case_lines=[]
    for c in case_ids:
        a,b,cc=[case_arm.get((c,x)) for x in 'ABC']
        line={'case_id':c,'A':a,'B':b,'C':cc,'B_minus_A':None if a is None or b is None else b-a,'C_minus_B':None if b is None or cc is None else cc-b,'C_minus_A':None if a is None or cc is None else cc-a}
        case_lines.append(line)
        for k in deltas:
            if line[k] is not None: deltas[k].append(line[k])
    with (out/'case_paired_results.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=['case_id','A','B','C','B_minus_A','C_minus_B','C_minus_A']); w.writeheader(); w.writerows(case_lines)
    # Cohort grouping
    p1={'CCB-01','CCB-02','CCB-03'}; p2={'CCB-04','CCB-05','CCB-06','CCB-07','CCB-08'}; p3={'CCB-09','CCB-10'}
    cohort_lines=[]
    for name,group in [('P1',p1),('P2',p2),('P3',p3)]:
        for arm in 'ABC':
            vals=[x['net_score'] for x in output_scores if x['case_id'] in group and x['arm']==arm]
            if vals: cohort_lines.append({'cohort':name,'arm':arm,'n':len(vals),'mean_net':statistics.mean(vals),'median_net':statistics.median(vals)})
    with (out/'cohort_summary.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=['cohort','arm','n','mean_net','median_net']); w.writeheader(); w.writerows(cohort_lines)
    # Inter-rater absolute score difference and ICC(2,1) on complete paired score rows.
    pairs=[]
    for (c,bid),rs in by_output.items():
        if len(rs)>=2: pairs.append((rs[0]['net_score'],rs[1]['net_score']))
    mad=statistics.mean(abs(a-b) for a,b in pairs) if pairs else None
    icc=None
    if len(pairs)>=2:
        matrix=[list(p) for p in pairs]; n=len(matrix); k=2
        grand=statistics.mean(v for row in matrix for v in row)
        rowmeans=[statistics.mean(row) for row in matrix]
        colmeans=[statistics.mean(matrix[i][j] for i in range(n)) for j in range(k)]
        ssr=k*sum((m-grand)**2 for m in rowmeans)
        ssc=n*sum((m-grand)**2 for m in colmeans)
        sse=sum((matrix[i][j]-rowmeans[i]-colmeans[j]+grand)**2 for i in range(n) for j in range(k))
        msr=ssr/(n-1); msc=ssc/(k-1); mse=sse/((n-1)*(k-1))
        denom=msr+(k-1)*mse+k*(msc-mse)/n
        if denom: icc=(msr-mse)/denom
    # Paired mean deltas + exploratory bootstrap CI.
    delta_info={}
    for k,vals in deltas.items():
        if vals:
            lo,hi=bootstrap_ci(vals)
            delta_info[k]={'n_cases':len(vals),'mean':statistics.mean(vals),'median':statistics.median(vals),'bootstrap_95_ci':[lo,hi]}
    report=['# Evaluation Results','',f'Complete rating rows used: {len(scored)}',f'Outputs with at least one rating: {len(output_scores)}',f'Outputs with 2+ ratings: {len(pairs)}','', '## Arm summary']
    for x in summary: report.append(f"- Arm {x['arm']}: n={x['outputs_scored']}, mean net={x['mean_net']:.2f}, median={x['median_net']:.2f}, range={x['min_net']:.2f}–{x['max_net']:.2f}")
    report += ['', '## Paired differences (exploratory bootstrap intervals)']
    for k,v in delta_info.items(): report.append(f"- {k}: n={v['n_cases']}, mean={v['mean']:.2f}, median={v['median']:.2f}, 95% bootstrap interval=[{v['bootstrap_95_ci'][0]:.2f}, {v['bootstrap_95_ci'][1]:.2f}]")
    report += ['', '## Inter-rater agreement',f"- Mean absolute difference in net scores: {mad:.2f}" if mad is not None else '- Mean absolute difference: not available (need paired ratings).',f"- ICC(2,1) absolute agreement: {icc:.3f}" if icc is not None else '- ICC(2,1): not estimable (insufficient paired ratings or zero/undefined variance).','', '## Cohort separation','Results are split into P1, P2 and P3 in `cohort_summary.csv`. Do not report a combined ten-case average as if all prompts have equal provenance.', '', '## Interpretation warning','One run per case per arm and ten cases support exploratory paired comparisons only. Do not claim statistical superiority or generalise to all case competitions. Review case-level deltas and error counts before updating the skill.']
    (out/'results_report.md').write_text('\n'.join(report)+'\n')
    (out/'analysis_metadata.json').write_text(json.dumps({'rating_rows_used':len(scored),'outputs':len(output_scores),'paired_rated_outputs':len(pairs),'inter_rater_MAD':mad,'ICC_2_1':icc,'paired_delta_summaries':delta_info},indent=2))
    print(f"Wrote results to {out}")

if __name__=='__main__': main()
