import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { validate } from '../skills/film-director/scripts/validate-manifest.mjs';
const s=JSON.parse(readFileSync(new URL('../examples/coffee-mystery/manifest.json',import.meta.url),'utf8'));
const fresh=()=>structuredClone(s);
function fail(name,modify,needle){test(name,()=>{const d=fresh();modify(d);assert.ok(validate(d).some(e=>e.includes(needle)),validate(d).join('\n'));});}
test('draft example',()=>assert.deepEqual(validate(fresh()),[]));
fail('gap',d=>d.shots[1].start_ms+=10,'gap or overlap');
fail('overlap',d=>d.shots[1].start_ms-=10,'gap or overlap');
fail('runtime',d=>d.brief.runtime_ms+=100,'master timeline ends');
fail('duplicate',d=>d.shots[1].id=d.shots[0].id,'duplicate ID');
fail('unknown character',d=>d.shots[0].character_ids=['CHAR-99'],'unknown characters ID');
fail('unknown asset',d=>d.shots[0].reference_ids=['MISSING'],'unknown assets ID');
fail('invalid cue',d=>d.audio_cues[0].end_ms=16000,'invalid timeline interval');
fail('wrong cue anchor',d=>d.audio_cues.at(-1).shot_anchor='S01-01','cue does not overlap anchor');
fail('short clip',d=>d.shots[0].generation.clip_duration_ms=1000,'source clip too short');
fail('prohibited',d=>d.assets[0].rights_status='prohibited','prohibited asset');
fail('ready gate',d=>d.status='ready_for_generation','locked writer decisions');
fail('ready QA',d=>d.status='ready_for_generation','passed QA');
fail('missing voice',d=>delete d.characters[0].voice.timbre,'timbre');
fail('silent',d=>d.brief.audio_policy='silent','non-silence cue');
fail('invalid fades',d=>d.audio_cues[1].fade_in_ms=4000,'invalid cue fade');
test('ready control with synthetic approvals',()=>{const d=fresh();d.status='ready_for_generation';d.writer_decisions.state='locked';for(const x of d.writer_decisions.log){x.status='confirmed';x.source='Synthetic test data only';}d.qa.verdict='pass';d.qa.issues=[];assert.deepEqual(validate(d),[]);});
fail('ready unknown rights',d=>{d.status='ready_for_generation';d.assets[0].rights_status='pending';},'unresolved asset rights');
fail('ready planned dependency',d=>{d.status='ready_for_generation';d.shots[0].generation.pre_generation_dependencies=[];},'planned reference missing');
fail('variants required',d=>d.variants=[],'minItems');
test('invalid input',()=>assert.equal(validate(null)[0],'manifest must be an object'));

function ready(){const d=fresh();d.status='ready_for_generation';d.writer_decisions.state='locked';for(const x of d.writer_decisions.log){x.status='confirmed';x.source='Synthetic test data only';}d.qa.verdict='pass';d.qa.issues=[];return d;}
test('confirmed voice cannot drift',()=>{const d=ready();d.characters[0].voice.timbre='Different voice';assert.ok(validate(d).some(e=>e.includes('confirmed voice differs')));});
test('confirmed cast cannot be removed',()=>{const d=ready();d.characters=[];for(const s of d.shots)s.character_ids=[];assert.ok(validate(d).some(e=>e.includes('confirmed characters differs')));});
for(const [name,change] of [
 ['reference list as object',d=>d.shots[0].reference_ids={}],
 ['null generation',d=>d.shots[0].generation=null],
 ['invalid variant runtime',d=>d.variants[0].runtime_ms=-1],
 ['unknown asset status',d=>d.assets[0].status='invented'],
 ['missing project ID',d=>delete d.project_id],
 ['malformed QA issues',d=>d.qa.issues=[null]],
 ['malformed decision',d=>d.writer_decisions.log=[null]],
 ['wrong brief type',d=>d.brief=[]],
]) test(name+' returns diagnostics',()=>{const d=fresh();change(d);assert.ok(validate(d).length>0);});
