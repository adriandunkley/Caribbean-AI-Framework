#!/usr/bin/env python3
"""Verify preserved release bytes and execute the current software suite.

This runner does not install a skill, call a model, or contact external services.
"""
from pathlib import Path
import argparse, datetime, hashlib, json, platform, re, subprocess, sys

ROOT=Path(__file__).resolve().parents[1]

def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()

def main():
 parser=argparse.ArgumentParser(description=__doc__)
 parser.add_argument('--record',action='store_true',help='Write evaluation/current-verification.json and test-output.txt')
 args=parser.parse_args()
 errors=[]
 provenance=json.loads((ROOT/'evaluation/source-manifest.json').read_text())
 for item in provenance['preserved_files']:
  p=ROOT/item['path']
  if not p.is_file() or sha(p)!=item['sha256']:errors.append('Preserved file mismatch: '+item['path'])
 skillfolders=[p for p in (ROOT/'skills').iterdir() if p.is_dir() and (p/'SKILL.md').is_file()]
 if len(skillfolders)!=1:errors.append('Expected one canonical skill')
 name=skillfolders[0].name
 packages=[]
 for host in ['claude','gemini','chatgpt']:
  p=ROOT/'platforms'/host/name
  if not (p/'SKILL.md').is_file():errors.append('Missing package: '+host);continue
  text=(p/'SKILL.md').read_text()
  if not re.search(r'^name: '+re.escape(name)+r'\s*$',text,re.M):errors.append('Package name mismatch: '+host)
  for link in re.findall(r'\]\(([^)]+)\)',text):
   if '://' in link or link.startswith('#'):continue
   if not (p/link.split('#')[0]).exists():errors.append('Unresolved package reference: '+host+'/'+link)
  packages.append({'host':host,'folder':str(p.relative_to(ROOT)),'files':sum(1 for f in p.rglob('*') if f.is_file() and '__pycache__' not in f.parts)})
 readme=(ROOT/'README.md').read_text()
 images=re.findall(r'<img[^>]+src="([^"]+)"',readme)
 for image in images:
  if not (ROOT/image).is_file():errors.append('Missing README image: '+image)
 suite=ROOT/'tests'/name
 testfiles=list(suite.glob('test*.py')) if suite.exists() else []
 command=[sys.executable,'-m','unittest','discover','-s',str(suite.relative_to(ROOT)),'-p','test*.py','-v'] if testfiles else None
 log='No deterministic code suite: this skill is a management workflow. See behavioural-cases.md.\n'
 count=0;exitcode=None
 if command:
  run=subprocess.run(command,cwd=ROOT,capture_output=True,text=True)
  log=run.stdout+run.stderr;exitcode=run.returncode
  match=re.search(r'Ran (\d+) tests?',log)
  count=int(match.group(1)) if match else 0
  if exitcode:errors.append('Software suite failed')
 sourcehashes={}
 for folder in ['skills','platforms','tests','plugins','examples','papers','tools']:
  for p in sorted((ROOT/folder).rglob('*')) if (ROOT/folder).exists() else []:
   if p.is_file() and '__pycache__' not in p.parts:sourcehashes[str(p.relative_to(ROOT))]=sha(p)
 result={'verified_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'release_date':'2026-12-03','status':'PASS' if not errors else 'FAIL','runtime':{'python':sys.version,'platform':platform.platform()},'preserved_files_checked':len(provenance['preserved_files']),'packages':packages,'command':(['python3',*command[1:]] if command else None),'tests_run':count,'test_exit_code':exitcode,'errors':errors,'source_sha256':sourcehashes,'test_source_status':'Executable verification for this release. Historical development counts in papers refer to their dated observations.','scope_limits':['No execution in Claude, Gemini or ChatGPT.','No human-participant or workplace-outcome validation.','Constructed examples are not real project assessments.','Tests check specified arithmetic, input handling and local protocol behaviour.']}
 if args.record:
  (ROOT/'evaluation/current-verification.json').write_text(json.dumps(result,indent=2)+'\n')
  (ROOT/'evaluation/test-output.txt').write_text(log)
 print(json.dumps({k:result[k] for k in ['status','preserved_files_checked','tests_run','errors']},indent=2))
 return 1 if errors else 0

if __name__=='__main__':raise SystemExit(main())
