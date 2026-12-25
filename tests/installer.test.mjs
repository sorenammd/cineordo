import test from 'node:test';
import assert from 'node:assert/strict';
import {mkdtempSync,existsSync,readFileSync,rmSync,symlinkSync,mkdirSync,readdirSync} from 'node:fs';
import {tmpdir} from 'node:os';
import {join,resolve,dirname} from 'node:path';
import {spawnSync} from 'node:child_process';
import {fileURLToPath} from 'node:url';
const root=resolve(dirname(fileURLToPath(import.meta.url)),'..'),cli=join(root,'bin/film-studio-kit.mjs');
const run=(...args)=>spawnSync(process.execPath,[cli,...args],{encoding:'utf8'});
for(const [target,dir] of [['claude-code','.claude'],['antigravity','.agents'],['codex','.agents']]){
 test(target+' dry-run, install and collision protection',()=>{
  const p=mkdtempSync(join(tmpdir(),'film-kit-test-'));try{
   const skill=join(p,dir,'skills','film-director');
   assert.equal(run('install',target,'--project',p,'--dry-run').status,0);
   assert.equal(existsSync(skill),false);
   assert.equal(run('install',target,'--project',p).status,0);
   assert.equal(existsSync(join(skill,'assets/production-manifest.schema.json')),true);
   assert.equal(readdirSync(join(skill,'references/roles')).length,15);
   const before=readFileSync(join(skill,'SKILL.md'),'utf8');
   assert.match(before,/references\/roles\/film-brief-intake.md/);
   assert.equal(run('install',target,'--project',p).status,1);
   assert.equal(readFileSync(join(skill,'SKILL.md'),'utf8'),before);
  }finally{rmSync(p,{recursive:true,force:true});}
 });
}
test('reject symlinked destination',()=>{const p=mkdtempSync(join(tmpdir(),'film-kit-test-'));try{mkdirSync(join(p,'outside'));symlinkSync(join(p,'outside'),join(p,'.agents'),'dir');assert.equal(run('install','codex','--project',p).status,1);assert.equal(existsSync(join(p,'outside','skills')),false);}finally{rmSync(p,{recursive:true,force:true});}});
test('reject illegal scope combination',()=>assert.equal(run('install','codex','--global','--project',root).status,1));
test('CLI validator on example',()=>assert.equal(run('validate',join(root,'examples/coffee-mystery/manifest.json')).status,0));
test('public plugin manifests',()=>{
 const get=p=>JSON.parse(readFileSync(join(root,p),'utf8')),version=get('package.json').version;
 for(const p of ['plugin.json','.antigravity-plugin/plugin.json','.claude-plugin/plugin.json']){assert.equal(get(p).version,version);assert.equal(get(p).name,'film-studio-kit');}
 assert.equal(get('.claude-plugin/marketplace.json').plugins[0].source,'./');
 assert.equal(Object.keys(get('package.json').dependencies??{}).length,0);
});

test('reject dangling skill collision and symlinked skills parent',()=>{
 const p=mkdtempSync(join(tmpdir(),'film-kit-test-'));try{
  mkdirSync(join(p,'.agents','skills'),{recursive:true});
  symlinkSync(join(p,'absent'),join(p,'.agents','skills','film-director'),'dir');
  assert.equal(run('install','codex','--project',p).status,1);
  const q=join(p,'second');mkdirSync(q);symlinkSync(join(p,'.agents','skills'),join(q,'.agents'),'dir');
  assert.equal(run('install','codex','--project',q,'--dry-run').status,1);
 }finally{rmSync(p,{recursive:true,force:true});}
});
