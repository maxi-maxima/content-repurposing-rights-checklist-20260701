#!/usr/bin/env python
import argparse, pathlib, csv, json, re
REQ=['source_url','license','creator','commercial_use','attribution']
def check(path):
    rows=list(csv.DictReader(open(path, newline='', encoding='utf-8'))); issues=[]
    for i,row in enumerate(rows,2):
        for k in REQ:
            if not row.get(k,'').strip(): issues.append((i,k,'missing'))
        lic=row.get('license','').lower()
        if lic in ('unknown','all rights reserved',''): issues.append((i,'license','unsafe'))
        if row.get('commercial_use','').lower() not in ('yes','no','unknown'): issues.append((i,'commercial_use','use yes/no/unknown'))
    return rows, issues
if __name__=='__main__':
    ap=argparse.ArgumentParser(description='Audit a CSV of media assets before repurposing clips, thumbnails, or posts.')
    ap.add_argument('csv'); ap.add_argument('--json', action='store_true')
    ns=ap.parse_args(); rows, issues=check(ns.csv)
    if ns.json: print(json.dumps({'assets':len(rows),'issues':issues}, indent=2))
    else:
        print(f'assets={len(rows)} issues={len(issues)}')
        for line,col,msg in issues: print(f'line {line}: {col} {msg}')
    raise SystemExit(1 if issues else 0)
