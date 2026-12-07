#!/usr/bin/env python3
"""Offline reproduction of the frozen Study 4 archives and source-table checks."""
from pathlib import Path
import argparse, hashlib, subprocess, sys, zipfile, json
root=Path(__file__).resolve().parents[1]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def gitsha(p):
 b=p.read_bytes();return hashlib.sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()
def verify():
 from restore_archives import restore
 restore()
 for line in (root/'SHA256SUMS').read_text().splitlines():
  h,p=line.split('  ',1)
  if sha(root/p)!=h:raise ValueError(f'Checksum mismatch: {p}')
 for p,h in [('study2-scenario-table.csv','9e4c9ab4bb5fb98ae92ed51cf3dfa5fd4219f09c'),('study3-sequence-outcomes.csv','d359c6588bc77870a20931c9dab119671bfed834')]:
  if gitsha(root/'tables'/'source'/p)!=h:raise ValueError(f'Upstream blob mismatch: {p}')
def run(folder,args,out=None):
 result=subprocess.run([sys.executable,*args],cwd=folder,check=True,capture_output=True,text=True)
 if out:(folder/out).write_text(result.stdout,encoding='utf-8')
 else:print(result.stdout.strip())
def stage(out,archive,db,label,draws,analysis):
 p=out/label;p.mkdir()
 with zipfile.ZipFile(root/archive) as z:z.extractall(p)
 run(p,[f'verify_{label}.py'],'replay-audit.json')
 run(p,['study/summarize.py','--db',db,'--out','rebuilt_tables','--draws',str(draws)])
 for f in (p/'tables').iterdir():
  if f.is_file() and f.read_bytes()!=(p/'rebuilt_tables'/f.name).read_bytes():raise ValueError(f'{label}: rebuilt table differs: {f.name}')
 run(p,['readout_data.py','--tables','rebuilt_tables'],'replay-readout.json')
 if analysis:run(p,[analysis,'--tables','rebuilt_tables'],'replay-analysis.json')
 print(f'{label}: all archived tables match')
 return p
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--main-only',action='store_true');ap.add_argument('--verify-only',action='store_true');args=ap.parse_args();verify();print('Distribution and upstream source hashes verified')
 if args.verify_only:sys.exit(0)
 out=root/'build'/'replay';out.mkdir(parents=True,exist_ok=False)
 p=stage(out,'study4/main.zip','main.sqlite','main',5000,'analyze_main.py')
 for f in (root/'study4'/'tables').glob('*.csv'):
  original=p/'tables'/f.name
  if not original.exists():original=p/'supplement'/f.name
  if f.read_bytes()!=original.read_bytes():raise ValueError(f'Selected export differs: {f.name}')
 if not args.main_only:
  stage(out,'development/two-family-pilot.zip','pilot.sqlite','pilot',0,None)
  c=stage(out,'development/calibration.zip','calibration.sqlite','calibration',5000,'calibration_analysis.py')
  if json.loads((c/'replay-analysis.json').read_text())['target_n_block']!=60:raise ValueError('Calibration did not select 60 families')
 print('Offline replication passed')
