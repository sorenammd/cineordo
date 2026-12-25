import copy, importlib.util, json, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('validate_manifest',ROOT/'skills/film-director/scripts/validate_manifest.py')
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
SAMPLE=json.loads((ROOT/'examples/coffee-mystery/manifest.json').read_text())
class ManifestTests(unittest.TestCase):
    def setUp(self): self.d=copy.deepcopy(SAMPLE)
    def check(self,phrase): self.assertTrue(any(phrase in x for x in m.validate(self.d)),m.validate(self.d))
    def test_draft_example(self):self.assertEqual(m.validate(self.d),[])
    def test_gap(self):self.d['shots'][1]['start_ms']+=10;self.check('gap or overlap')
    def test_overlap(self):self.d['shots'][1]['start_ms']-=10;self.check('gap or overlap')
    def test_runtime(self):self.d['brief']['runtime_ms']+=100;self.check('master timeline ends')
    def test_duplicate(self):self.d['shots'][1]['id']=self.d['shots'][0]['id'];self.check('duplicate ID')
    def test_unknown_character(self):self.d['shots'][0]['character_ids']=['CHAR-99'];self.check('unknown characters ID')
    def test_unknown_asset(self):self.d['shots'][0]['reference_ids']=['MISSING'];self.check('unknown assets ID')
    def test_invalid_cue(self):self.d['audio_cues'][0]['end_ms']=16000;self.check('invalid timeline interval')
    def test_wrong_cue_anchor(self):self.d['audio_cues'][-1]['shot_anchor']='S01-01';self.check('cue does not overlap anchor')
    def test_short_clip(self):self.d['shots'][0]['generation']['clip_duration_ms']=1000;self.check('source clip too short')
    def test_prohibited(self):self.d['assets'][0]['rights_status']='prohibited';self.check('prohibited asset')
    def test_ready_gate(self):self.d['status']='ready_for_generation';self.check('locked writer decisions');self.check('passed QA')
    def test_missing_voice(self):del self.d['characters'][0]['voice']['timbre'];self.check('timbre')
    def test_silent(self):self.d['brief']['audio_policy']='silent';self.check('non-silence cue')
    def test_invalid_fades(self):self.d['audio_cues'][1]['fade_in_ms']=4000;self.check('invalid cue fade')
    def test_ready_control(self):
        # Synthetic approval and QA for exercising validator, not actual writer or production approval.
        self.d['status']='ready_for_generation';self.d['writer_decisions']['state']='locked'
        for item in self.d['writer_decisions']['log']:
            item['status']='confirmed';item['source']='Synthetic test data only'
        self.d['qa']['verdict']='pass';self.d['qa']['issues']=[]
        self.assertEqual(m.validate(self.d),[])
    def test_ready_unknown_rights(self):
        self.d['status']='ready_for_generation';self.d['assets'][0]['rights_status']='pending';self.check('unresolved asset rights')
    def test_ready_planned_dependency(self):
        self.d['status']='ready_for_generation';self.d['shots'][0]['generation']['pre_generation_dependencies']=[];self.check('planned reference missing')
    def test_confirmed_voice_drift(self):
        self.test_ready_control();self.d['characters'][0]['voice']['timbre']='Different voice';self.check('confirmed voice differs')
    def test_confirmed_cast_removed(self):
        self.test_ready_control();self.d['characters']=[]
        for shot in self.d['shots']:shot['character_ids']=[]
        self.check('confirmed characters differs')
    def test_malformed_inputs_return_diagnostics(self):
        for key,value in [('brief',[]),('qa',None),('writer_decisions',42)]:
            with self.subTest(key=key):
                d=copy.deepcopy(SAMPLE);d[key]=value;self.assertTrue(m.validate(d))
    def test_invalid_reference_list(self):
        self.d['shots'][0]['reference_ids']={};self.check('schema')
    def test_variants_required(self):
        self.d['variants']=[];self.check('minItems')
if __name__=='__main__':unittest.main()
