#!/usr/bin/env node
// Zero-dependency semantic counterpart to the optional Python validator.
import { readFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { resolve } from 'node:path';
import { checkSchema } from './schema-check.mjs';
import { isDeepStrictEqual } from 'node:util';

const schema=JSON.parse(readFileSync(new URL('../assets/production-manifest.schema.json',import.meta.url),'utf8'));
const fields=['brief','writer_decisions','characters','assets','beats','scenes','shots','audio_cues','variants','qa'];
const required=['concept','objective','audience','platform','placement','genre','narrative_style','visual_style','tone','language','runtime_ms','aspect_ratio','characters','ending_intent','audio_policy','content_boundaries','budget_constraints','accessibility','reference_policy','hook'];
const collections=['characters','assets','beats','scenes','shots','audio_cues','variants'];
const routes=['text_to_video','image_to_video','first_last_frame','reference_conditioned','actual_footage','post_composite','manual'];
const rights=['original','cleared','pending','prohibited'];
const obj=x=>x!==null&&typeof x==='object'&&!Array.isArray(x);
const list=x=>Array.isArray(x)?x:[];
const known=x=>x!==null&&x!==undefined&&x!==''&&x!==false&&(!Array.isArray(x)||x.length>0)&&(typeof x!=='number'||x!==0);
const cleared=x=>['original','cleared'].includes(x);
export function validate(d) {
 const errs=[], err=s=>errs.push(s);
 if(!obj(d))return ['manifest must be an object'];
 const structural=checkSchema(d,schema);if(structural.length)return structural;
 if(d.schema_version!=='1.0.0')err('unsupported schema_version');
 const missing=fields.filter(f=>!(f in d));if(missing.length)return [...errs,'missing top-level fields: '+missing.join(', ')];
 for(const f of ['brief','writer_decisions','qa'])if(!obj(d[f]))return [...errs,f+' must be an object'];
 const ids={};
 for(const k of collections){ids[k]=new Map();if(!Array.isArray(d[k]))err(k+' must be an array');
  for(const [i,x] of list(d[k]).entries()){if(!obj(x)||typeof x.id!=='string'||!x.id){err(k+'['+i+']: missing ID');continue;}if(ids[k].has(x.id))err(k+': duplicate ID '+x.id);ids[k].set(x.id,x);}
 }
 const b=d.brief,runtime=b.runtime_ms,ready=d.status==='ready_for_generation';
 if(!Number.isInteger(runtime)||runtime<=0)return [...errs,'invalid runtime_ms'];
 for(const f of required.filter(f=>f!=='characters'))if(b[f]===null||b[f]===undefined||b[f]==='')err('missing brief field '+f);
 if(!['draft','needs_writer_input','ready_for_generation'].includes(d.status))err('invalid status');
 const log=list(d.writer_decisions.log),decs=new Map(log.filter(obj).map(x=>[x.field,x]));
 const isDecision=x=>x&&['confirmed','delegated'].includes(x.status)&&known(x.value)&&known(x.source);
 if(ready){
  if(d.writer_decisions.state!=='locked')err('ready requires locked writer decisions');
  if(decs.size!==log.length)err('duplicate writer decision fields');
  for(const f of required)if(!isDecision(decs.get(f)))err('ready requires confirmed/delegated writer decision: '+f);
  for(const f of required.filter(f=>!['characters','runtime_ms'].includes(f)))if(decs.get(f)?.status==='confirmed'&&!isDeepStrictEqual(decs.get(f).value,b[f]))err('confirmed decision differs from brief: '+f);
  if(decs.get('runtime_ms')?.status==='confirmed'&&decs.get('runtime_ms').value!==String(runtime))err('confirmed runtime differs from brief');
 }
 const jsonMatches=(value,expected)=>{try{return isDeepStrictEqual(JSON.parse(value),expected);}catch{return false;}};
 if(ready&&decs.get('characters')?.status==='confirmed'&&!jsonMatches(decs.get('characters').value,list(d.characters).map(c=>({id:c.id,name:c.name}))))err('confirmed characters differs from cast');
 function ref(label,k,id){const x=ids[k].get(id);if(!x)err(label+': unknown '+k+' ID '+id);return x;}
 function asset(label,id){const a=ref(label,'assets',id);if(!a)return;
  if(!rights.includes(a.rights_status))err(label+': unknown rights status');
  if(a.rights_status==='prohibited')err(label+': prohibited asset');
  if(ready&&(!cleared(a.rights_status)||a.status==='blocked'))err(label+': unresolved asset rights/status');
  if(a.status==='existing'&&!known(a.locator))err(label+': existing asset lacks locator');
  if(ready&&a.status==='planned'&&!known(a.creation_plan))err(label+': planned asset lacks creation plan');
 }
 function interval(label,x){const {start_ms:s,end_ms:e}=x;if(!Number.isInteger(s)||!Number.isInteger(e)||s<0||s>=e||e>runtime){err(label+': invalid timeline interval');return null;}return [s,e];}
 for(const [id,c] of ids.characters){
  for(const f of ['name','age','face','body','wardrobe','behavior','motivation','arc','voice','invariants'])if(!known(c[f]))err(id+': missing '+f);
  const v=obj(c.voice)?c.voice:{};if(!obj(c.voice))err(id+': invalid voice');
  for(const f of ['mode','language','accent','register','timbre','pace','diction','delivery'])if(!known(v[f]))err(id+': missing voice '+f);
  if(!['speaking','voiceover','silent'].includes(v.mode))err(id+': invalid voice mode');
  if(ready){for(const f of ['age','face','body','voice']){const row=decs.get(id+'.'+f);if(!isDecision(row))err(id+': writer decision missing for '+f);
    if(row?.status==='confirmed'&&!(f==='voice'?jsonMatches(row.value,c.voice):isDeepStrictEqual(row.value,c[f])))err(id+': confirmed '+f+' differs from character');}
   if(!cleared(c.rights_status))err(id+': character rights unresolved');
   if(c.identity_type==='real'&&c.rights_status!=='cleared')err(id+': real character requires cleared rights');
  }
  for(const a of list(c.reference_ids))asset(id,a);
 }
 for(const [id,beat] of ids.beats)interval(id,beat);
 if(['shots','scenes','beats','variants'].some(k=>!ids[k].size))err('at least one shot, scene, beat and variant required');
 let cursor=0;
 for(const [id,s] of ids.shots){
  const t=interval(id,s);if(t){if(t[0]!==cursor)err(id+': timeline gap or overlap, expected '+cursor+', got '+t[0]);cursor=t[1];}
  ref(id,'scenes',s.scene_id);const beat=ref(id,'beats',s.beat_id);
  if(t&&beat&&!(beat.start_ms<=t[0]&&t[1]<=beat.end_ms))err(id+': shot outside referenced beat');
  for(const f of ['purpose','action','blocking','start_state','end_state','storyboard_start','storyboard_end','transition_in','transition_out','overlay'])if(!known(s[f]))err(id+': missing '+f);
  for(const f of ['size','angle','lens_intent','framing','movement','focus','lighting'])if(!known(s.camera?.[f]))err(id+': missing camera '+f);
  for(const c of list(s.character_ids))ref(id,'characters',c);for(const a of list(s.reference_ids))asset(id,a);
  for(const c of list(s.audio_cue_ids)){const cue=ref(id,'audio_cues',c);if(cue&&t&&!(cue.start_ms<t[1]&&cue.end_ms>t[0]))err(id+': audio cue '+c+' does not overlap shot');}
  const g=s.generation??{};if(!routes.includes(g.route))err(id+': invalid production route');
  if(['provider','model_version','capability_verification','prompt','fallback'].some(f=>!known(g[f])))err(id+': incomplete generation plan');
  if(t&&(!Number.isInteger(g.clip_duration_ms)||g.clip_duration_ms<t[1]-t[0]))err(id+': source clip too short');
  for(const a of list(g.pre_generation_dependencies))asset(id,a);
  if(ready)for(const a of list(s.reference_ids))if(ids.assets.get(a)?.status==='planned'&&!list(g.pre_generation_dependencies).includes(a))err(id+': planned reference missing from dependency order');
 }
 if(cursor!==runtime)err('master timeline ends at '+cursor+', expected '+runtime);
 for(const [id,c] of ids.audio_cues){
  const t=interval(id,c),a=ref(id,'shots',c.shot_anchor);
  if(t&&a&&!(t[0]<a.end_ms&&t[1]>a.start_ms))err(id+': cue does not overlap anchor');
  if(c.asset_id!==null&&c.asset_id!==undefined)asset(id,c.asset_id);
  if(c.rights_status==='prohibited'||ready&&!cleared(c.rights_status))err(id+': cue rights not clear');
  if(b.audio_policy==='silent'&&c.track!=='silence')err(id+': non-silence cue in silent plan');
  if(t&&(!Number.isInteger(c.fade_in_ms)||!Number.isInteger(c.fade_out_ms)||c.fade_in_ms<0||c.fade_out_ms<0||c.fade_in_ms+c.fade_out_ms>t[1]-t[0]))err(id+': invalid cue fade');
 }
 if(ready&&(d.qa.verdict!=='pass'||list(d.qa.issues).some(x=>x?.severity==='blocker'&&x?.state==='open')))err('ready requires passed QA with no open blockers');
 return errs;
}
if(process.argv[1]&&resolve(process.argv[1])===fileURLToPath(import.meta.url)){
 try{const path=process.argv[2];if(!path)throw new Error('Usage: node validate-manifest.mjs MANIFEST.json');const e=validate(JSON.parse(readFileSync(path,'utf8')));if(e.length){console.error('FAIL\n- '+e.join('\n- '));process.exitCode=1;}else console.log('PASS: bundled structure and semantic checks; creative, rights and actual assets require review.');}
 catch(e){console.error('INVALID: '+e.message);process.exitCode=1;}
}
