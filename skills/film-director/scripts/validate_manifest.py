#!/usr/bin/env python3
"""Mechanical review of the Film Studio Kit manifest. No video generation or network."""
import argparse, json, sys, importlib.util
from pathlib import Path

_spec=importlib.util.spec_from_file_location('film_schema_check',Path(__file__).with_name('schema_check.py'))
_checker=importlib.util.module_from_spec(_spec);_spec.loader.exec_module(_checker)
SCHEMA=json.loads((Path(__file__).resolve().parents[1]/'assets/production-manifest.schema.json').read_text(encoding='utf-8'))
REQUIRED_DECISIONS={'concept','objective','audience','platform','placement','genre','narrative_style','visual_style','tone','language','runtime_ms','aspect_ratio','characters','ending_intent','audio_policy','content_boundaries','budget_constraints','accessibility','reference_policy','hook'}
ROUTES={'text_to_video','image_to_video','first_last_frame','reference_conditioned','actual_footage','post_composite','manual'}
RIGHTS={'original','cleared','pending','prohibited'}
FIELDS={'brief','writer_decisions','characters','assets','beats','scenes','shots','audio_cues','variants','qa'}
def validate(d):
    errors=[]
    def err(s): errors.append(s)
    if not isinstance(d,dict): return ['manifest must be an object']
    structural=_checker.check_schema(d,SCHEMA)
    if structural:return structural
    if d.get('schema_version')!='1.0.0':err('unsupported schema_version')
    if FIELDS-set(d):return errors+['missing top-level fields: '+', '.join(sorted(FIELDS-set(d)))]
    def index(collection):
        out={}
        if not isinstance(d[collection],list):
            err(collection+' must be an array');return out
        for i,item in enumerate(d[collection]):
            if not isinstance(item,dict) or not isinstance(item.get('id'),str) or not item['id']:
                err(f'{collection}[{i}]: missing ID');continue
            if item['id'] in out:err(f'{collection}: duplicate ID {item["id"]}')
            out[item['id']]=item
        return out
    ids={k:index(k) for k in ('characters','assets','beats','scenes','shots','audio_cues','variants')}
    brief=d['brief']; runtime=brief.get('runtime_ms')
    if type(runtime)!=int or runtime<=0:return errors+['invalid runtime_ms']
    for field in REQUIRED_DECISIONS-{'characters'}:
        if field not in brief or brief[field] in ('',None):err('missing brief field '+field)
    ready=d.get('status')=='ready_for_generation'
    if d.get('status') not in ('draft','needs_writer_input','ready_for_generation'):err('invalid status')
    decision=d['writer_decisions']
    if ready:
        if decision.get('state')!='locked':err('ready requires locked writer decisions')
        log=decision.get('log',[])
        decs={x.get('field'):x for x in log}
        if len(decs)!=len(log):err('duplicate writer decision fields')
        for field in REQUIRED_DECISIONS:
            row=decs.get(field,{})
            if row.get('status') not in ('confirmed','delegated') or not row.get('value') or not row.get('source'):
                err(f'ready requires confirmed/delegated writer decision: {field}')
        for field in REQUIRED_DECISIONS-{'characters','runtime_ms'}:
            row=decs.get(field,{})
            if row.get('status')=='confirmed' and row.get('value')!=brief.get(field):
                err('confirmed decision differs from brief: '+field)
        if decs.get('runtime_ms',{}).get('status')=='confirmed' and decs['runtime_ms'].get('value')!=str(runtime):
            err('confirmed runtime differs from brief')
    def json_matches(value,expected):
        try:return json.loads(value)==expected
        except (ValueError,TypeError):return False
    if ready and decs.get('characters',{}).get('status')=='confirmed' and not json_matches(decs['characters']['value'],[{'id':c['id'],'name':c['name']} for c in d['characters']]):
        err('confirmed characters differs from cast')
    def ref(label,category,key):
        if key not in ids[category]:err(f'{label}: unknown {category} ID {key}');return None
        return ids[category][key]
    def asset_ref(label,key):
        a=ref(label,'assets',key)
        if a:
            if a.get('rights_status') not in RIGHTS:err(label+': unknown rights status')
            if a.get('rights_status')=='prohibited':err(label+': prohibited asset')
            if ready and (a.get('rights_status') not in ('original','cleared') or a.get('status')=='blocked'):
                err(label+': unresolved asset rights/status')
            if a.get('status')=='existing' and not a.get('locator'):err(label+': existing asset lacks locator')
            if ready and a.get('status')=='planned' and not a.get('creation_plan'):
                err(label+': planned asset lacks creation plan')
        return a
    def interval(label,x):
        a,b=x.get('start_ms'),x.get('end_ms')
        if type(a)!=int or type(b)!=int or not(0<=a<b<=runtime):err(label+': invalid timeline interval');return None
        return a,b
    for cid,c in ids['characters'].items():
        for field in ('name','age','face','body','wardrobe','behavior','motivation','arc','voice','invariants'):
            if not c.get(field):err(f'{cid}: missing {field}')
        v=c.get('voice',{})
        if not isinstance(v,dict):err(cid+': invalid voice');v={}
        for field in ('mode','language','accent','register','timbre','pace','diction','delivery'):
            if not v.get(field):err(f'{cid}: missing voice {field}')
        if v.get('mode') not in ('speaking','voiceover','silent'):err(cid+': invalid voice mode')
        if ready:
            for field in ('age','face','body','voice'):
                row=decs.get(f'{cid}.{field}',{})
                if row.get('status') not in ('confirmed','delegated') or not row.get('value') or not row.get('source'):
                    err(f'{cid}: writer decision missing for {field}')
                if row.get('status')=='confirmed' and not (json_matches(row.get('value'),c['voice']) if field=='voice' else row.get('value')==c.get(field)):
                    err(f'{cid}: confirmed {field} differs from character')
            if c.get('rights_status') not in ('original','cleared'):err(cid+': character rights unresolved')
            if c.get('identity_type')=='real' and c.get('rights_status')!='cleared':err(cid+': real character requires cleared rights')
        for aid in c.get('reference_ids',[]):asset_ref(cid,aid)
    for bid,beat in ids['beats'].items():interval(bid,beat)
    if not ids['shots'] or not ids['scenes'] or not ids['beats'] or not ids['variants']:err('at least one shot, scene, beat and variant required')
    cursor=0
    for sid,shot in ids['shots'].items():
        times=interval(sid,shot)
        if times:
            a,b=times
            if a!=cursor:err(f'{sid}: timeline gap or overlap, expected {cursor}, got {a}')
            cursor=b
        ref(sid,'scenes',shot.get('scene_id'))
        beat=ref(sid,'beats',shot.get('beat_id'))
        if times and beat and not (beat.get('start_ms',0)<=a and b<=beat.get('end_ms',0)):
            err(sid+': shot outside referenced beat')
        for field in ('purpose','action','blocking','start_state','end_state','storyboard_start','storyboard_end','transition_in','transition_out','overlay'):
            if not shot.get(field):err(f'{sid}: missing {field}')
        for field in ('size','angle','lens_intent','framing','movement','focus','lighting'):
            if not shot.get('camera',{}).get(field):err(f'{sid}: missing camera {field}')
        for cid in shot.get('character_ids',[]):ref(sid,'characters',cid)
        for aid in shot.get('reference_ids',[]):asset_ref(sid,aid)
        for aid in shot.get('audio_cue_ids',[]):
            cue=ref(sid,'audio_cues',aid)
            if cue and times and not(cue.get('start_ms',runtime)<b and cue.get('end_ms',0)>a):err(f'{sid}: audio cue {aid} does not overlap shot')
        g=shot.get('generation',{})
        if g.get('route') not in ROUTES:err(sid+': invalid production route')
        if not all(g.get(f) for f in ('provider','model_version','capability_verification','prompt','fallback')):
            err(sid+': incomplete generation plan')
        if times and (type(g.get('clip_duration_ms'))!=int or g['clip_duration_ms']<b-a):
            err(sid+': source clip too short')
        for aid in g.get('pre_generation_dependencies',[]):asset_ref(sid,aid)
        if ready:
            for aid in shot.get('reference_ids',[]):
                ax=ids['assets'].get(aid,{})
                if ax.get('status')=='planned' and aid not in g.get('pre_generation_dependencies',[]):
                    err(sid+': planned reference missing from dependency order')
    if cursor!=runtime:err(f'master timeline ends at {cursor}, expected {runtime}')
    for cid,c in ids['audio_cues'].items():
        times=interval(cid,c)
        anchor=ref(cid,'shots',c.get('shot_anchor'))
        if times and anchor and not(c['start_ms']<anchor.get('end_ms',0) and c['end_ms']>anchor.get('start_ms',runtime)):
            err(cid+': cue does not overlap anchor')
        if c.get('asset_id') is not None:asset_ref(cid,c['asset_id'])
        if c.get('rights_status')=='prohibited' or ready and c.get('rights_status') not in ('original','cleared'):err(cid+': cue rights not clear')
        if brief.get('audio_policy')=='silent' and c.get('track')!='silence':err(cid+': non-silence cue in silent plan')
        if times and (type(c.get('fade_in_ms'))!=int or type(c.get('fade_out_ms'))!=int or c['fade_in_ms']<0 or c['fade_out_ms']<0 or c['fade_in_ms']+c['fade_out_ms']>times[1]-times[0]):
            err(cid+': invalid cue fade')
    if ready and (d['qa'].get('verdict')!='pass' or any(i.get('severity')=='blocker' and i.get('state')=='open' for i in d['qa'].get('issues',[]))):
        err('ready requires passed QA with no open blockers')
    return errors
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('manifest',type=Path);p.add_argument('--schema',action='store_true');args=p.parse_args()
    try:
        d=json.loads(args.manifest.read_text(encoding='utf-8'))
        problems=validate(d)
        if args.schema:
            try: import jsonschema
            except ImportError: print('ERROR: --schema needs jsonschema installed');return 2
            sc=json.loads((Path(__file__).resolve().parents[1]/'assets/production-manifest.schema.json').read_text())
            problems += [f'schema {list(e.path)}: {e.message}' for e in jsonschema.Draft202012Validator(sc).iter_errors(d)]
    except (OSError,ValueError,TypeError,KeyError,AttributeError) as e:
        print('INVALID:',e);return 1
    if problems:
        print('FAIL\n- '+'\n- '.join(problems));return 1
    print('PASS: structural/timeline validation only; creative, rights and actual assets require review.');return 0
if __name__=='__main__':sys.exit(main())
