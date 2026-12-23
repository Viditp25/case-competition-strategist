#!/usr/bin/env python3
"""Copy CCB-01_A.md ... CCB-10_C.md into randomly labelled blind output files."""
import argparse, csv, shutil
from pathlib import Path


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--raw-dir',required=True,help='Contains CCB-01_A.md, CCB-01_B.md, CCB-01_C.md, etc.')
    ap.add_argument('--out-dir',required=True)
    ap.add_argument('--key',default=str(Path(__file__).parent/'admin'/'arm_key.csv'))
    ap.add_argument('--allow-partial',action='store_true')
    args=ap.parse_args()
    raw=Path(args.raw_dir); out=Path(args.out_dir); key=Path(args.key)
    if not raw.is_dir(): raise SystemExit(f'Raw directory not found: {raw}')
    if not key.is_file(): raise SystemExit(f'Admin key not found: {key}')
    out.mkdir(parents=True,exist_ok=True)
    rows=list(csv.DictReader(key.open(newline='',encoding='utf-8-sig')))
    manifest=[]; missing=[]
    for row in rows:
        source=raw/(row['case_id']+'_'+row['arm']+'.md')
        dest=out/(row['blind_id']+'.md')
        if not source.is_file():
            missing.append(str(source)); continue
        body=source.read_text(encoding='utf-8')
        # Only the wrapper is added; answer text is preserved byte-for-byte after UTF-8 decoding.
        dest.write_text(f"<!-- Anonymous output: {row['blind_id']} | Case: {row['case_id']} -->\n\n"+body,encoding='utf-8')
        manifest.append({'blind_id':row['blind_id'],'case_id':row['case_id'],'file':dest.name})
    if missing and not args.allow_partial:
        for item in manifest: (out/item['file']).unlink(missing_ok=True)
        raise SystemExit('Missing raw outputs; no blind pack created:\n'+'\n'.join(missing))
    with (out/'blind_manifest.csv').open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=['blind_id','case_id','file']); w.writeheader(); w.writerows(manifest)
    print(f'Prepared {len(manifest)} blind outputs in {out}')
    if missing:
        print('Missing outputs (partial pack):')
        for item in missing: print(' - '+item)
    print('Before sharing, inspect files for accidental self-identification or explicit arm labels.')

if __name__=='__main__': main()
