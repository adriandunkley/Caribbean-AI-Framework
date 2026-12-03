#!/usr/bin/env python3
"""Create a platform upload ZIP from the reviewed complete folder."""
from pathlib import Path
import argparse, zipfile

ROOT=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('platform', choices=['claude','gemini','chatgpt'])
a=p.parse_args()
folders=[x for x in (ROOT/'platforms'/a.platform).iterdir() if x.is_dir() and (x/'SKILL.md').is_file()]
if len(folders)!=1: raise SystemExit('Expected one complete skill folder')
folder=folders[0]
out=ROOT/'dist';out.mkdir(exist_ok=True)
target=out/(folder.name+'-'+a.platform+'.zip')
with zipfile.ZipFile(target,'w',compression=zipfile.ZIP_DEFLATED) as z:
 for f in sorted(folder.rglob('*')):
  if f.is_file() and '__pycache__' not in f.parts: z.write(f,f.relative_to(folder.parent))
print(target)
