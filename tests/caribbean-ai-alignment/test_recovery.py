"""Fresh release verification, 2026-12-03. All inputs are constructed."""
from pathlib import Path
import copy, importlib.util, itertools, json, random, subprocess, sys, unittest

ROOT=Path(__file__).resolve().parents[2]
SCRIPT=ROOT/'skills/caribbean-ai-alignment/scripts/caribbean_alignment.py'
spec=importlib.util.spec_from_file_location('caribbean_alignment',SCRIPT)
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
EXAMPLE=ROOT/'examples/caribbean-ai-alignment/complete-local-review.json'

class AlignmentVerification(unittest.TestCase):
 def setUp(self):self.p=json.loads(EXAMPLE.read_text())
 def test_endpoints_and_complete_status(self):
  for rating,score,status in [(0,0,'CONTROL_GAPS'),(4,100,'HUMAN_REVIEW')]:
   for d in self.p['ratings'].values():d['rating']=rating
   r=m.assess_alignment(self.p);self.assertEqual(r['alignment_score'],score);self.assertEqual(r['status'],status)
 def test_article_missing_case(self):
  p=json.loads((EXAMPLE.parent/'incomplete-local-review.json').read_text());r=m.assess_alignment(p)
  self.assertEqual((r['alignment_score'],r['observed_score'],r['coverage_percent'],r['missing_evidence_range']),(None,57.1,87.5,[50,62.5]));self.assertEqual(r['status'],'INCOMPLETE')
 def test_all_unknown(self):
  for d in self.p['ratings'].values():d.update(rating=None,evidence_ids=[])
  r=m.assess_alignment(self.p);self.assertIsNone(r['observed_score']);self.assertEqual(r['missing_evidence_range'],[0,100]);self.assertEqual(r['coverage_percent'],0)
 def test_critical_overrides_100(self):
  p=json.loads((EXAMPLE.parent/'critical-concern.json').read_text());r=m.assess_alignment(p)
  self.assertEqual(r['alignment_score'],100);self.assertEqual(r['status'],'CRITICAL_REVIEW')
 def test_critical_overrides_missingness(self):
  self.p['ratings']['participation']['rating']=None;self.p['gates']['rights_safety']['status']='open'
  self.assertEqual(m.assess_alignment(self.p)['status'],'CRITICAL_REVIEW')
 def test_unknown_gate_prevents_release_status(self):
  self.p['gates']['human_remedy'].update(status='unknown',evidence_ids=[])
  self.assertEqual(m.assess_alignment(self.p)['status'],'INCOMPLETE')
 def test_high_average_does_not_hide_gap(self):
  for d in self.p['ratings'].values():d['rating']=4
  self.p['ratings']['data']['rating']=2;r=m.assess_alignment(self.p)
  self.assertEqual(r['alignment_score'],93.8);self.assertEqual(r['status'],'CONTROL_GAPS');self.assertEqual(r['control_gaps'],['data'])
 def test_80_seeded_monotonic_transitions(self):
  rng=random.Random(20261203);names=list(m.DOMAINS)
  for _ in range(80):
   p=copy.deepcopy(self.p)
   for d in p['ratings'].values():d['rating']=rng.randrange(5)
   chosen=rng.choice(names);p['ratings'][chosen]['rating']=rng.randrange(4)
   before=m.assess_alignment(p)['alignment_score'];p['ratings'][chosen]['rating']+=1
   self.assertGreater(m.assess_alignment(p)['alignment_score'],before)
 def test_two_unknowns_all_25_completions(self):
  names=list(m.DOMAINS)[:2]
  for k in names:self.p['ratings'][k].update(rating=None,evidence_ids=[])
  lo,hi=m.assess_alignment(self.p)['missing_evidence_range'];scores=[]
  for values in itertools.product(range(5),repeat=2):
   p=copy.deepcopy(self.p)
   for k,v in zip(names,values):p['ratings'][k].update(rating=v,evidence_ids=['E1'])
   score=m.assess_alignment(p)['alignment_score'];scores.append(score);self.assertLessEqual(lo,score);self.assertLessEqual(score,hi)
  self.assertEqual((min(scores),max(scores)),(lo,hi))
 def test_invalid_rating_types(self):
  for value in [True,1.2,'3',-1,5,[],{}]:
   self.p['ratings']['data']['rating']=value
   with self.subTest(value=value),self.assertRaises(m.ValidationError):m.assess_alignment(self.p)
 def test_missing_and_extra_domains(self):
  for mutation in ['missing','extra']:
   p=copy.deepcopy(self.p)
   if mutation=='missing':del p['ratings']['data']
   else:p['ratings']['new']=p['ratings']['data']
   with self.assertRaises(m.ValidationError):m.assess_alignment(p)
 def test_evidence_required_for_known_finding(self):
  for group,key in [('ratings','data'),('gates','human_remedy')]:
   p=copy.deepcopy(self.p);p[group][key]['evidence_ids']=[]
   with self.assertRaises(m.ValidationError):m.assess_alignment(p)
 def test_evidence_references_and_unique_ids(self):
  p=copy.deepcopy(self.p);p['ratings']['data']['evidence_ids']=['not-registered']
  with self.assertRaises(m.ValidationError):m.assess_alignment(p)
  self.p['evidence'].append(copy.deepcopy(self.p['evidence'][0]))
  with self.assertRaises(m.ValidationError):m.assess_alignment(self.p)
 def test_dates_and_future_evidence(self):
  for value in ['2026-02-30','20261203','2026-12-04']:
   self.p['evidence'][0]['date']=value
   with self.subTest(value=value),self.assertRaises(m.ValidationError):m.assess_alignment(self.p)
 def test_empty_context_not_assumed(self):
  for key in ['jurisdictions','communities','languages']:
   p=copy.deepcopy(self.p);p['context'][key]=[]
   with self.assertRaises(m.ValidationError):m.assess_alignment(p)
 def test_invalid_gate_state_and_missing_gate(self):
  self.p['gates']['human_remedy']['status']='approved'
  with self.assertRaises(m.ValidationError):m.assess_alignment(self.p)
  del self.p['gates']['human_remedy']
  with self.assertRaises(m.ValidationError):m.assess_alignment(self.p)
 def test_json_duplicate_and_nonfinite_rejected(self):
  for raw in ['{"a":1,"a":2}','{"a":NaN}','{"a":Infinity}']:
   with self.assertRaises(m.ValidationError):m.strict_json_loads(raw)
 def test_hash_is_order_independent_and_evidence_sensitive(self):
  a=m.assess_alignment(self.p)['assessment_sha256'];p=dict(reversed(list(self.p.items())))
  self.assertEqual(a,m.assess_alignment(p)['assessment_sha256'])
  p=copy.deepcopy(self.p);p['evidence'][0]['description']+=' additional evidence'
  self.assertNotEqual(a,m.assess_alignment(p)['assessment_sha256'])
 def test_result_is_snapshot_of_input(self):
  r=m.assess_alignment(self.p);self.p['ratings']['data']['rating']=0;self.p['context']['languages'].append('changed')
  self.assertEqual(r['domain_ratings']['data']['rating'],3);self.assertEqual(len(r['context']['languages']),1)
 def test_unknown_root_fields_rejected(self):
  self.p['deployment_approved']=True
  with self.assertRaises(m.ValidationError):m.assess_alignment(self.p)
 def test_actual_cli_and_rubric(self):
  r=subprocess.run([sys.executable,str(SCRIPT),str(EXAMPLE)],capture_output=True,text=True,check=True)
  self.assertEqual(json.loads(r.stdout),m.assess_alignment(self.p))
  r=subprocess.run([sys.executable,str(SCRIPT),'--rubric'],capture_output=True,text=True,check=True)
  self.assertEqual(json.loads(r.stdout),m.explain_rubric())
 def test_actual_cli_rejects_bad_input_without_score(self):
  r=subprocess.run([sys.executable,str(SCRIPT),'-'],input='{"rubric_version":NaN}',capture_output=True,text=True)
  self.assertEqual(r.returncode,2);self.assertEqual(r.stdout,'');self.assertIn('error',json.loads(r.stderr))

if __name__=='__main__':unittest.main()
