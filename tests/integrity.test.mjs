import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync, readdirSync, existsSync } from 'node:fs';
import { resolve, dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
const root=resolve(dirname(fileURLToPath(import.meta.url)),'..');
test('all specialists match the standalone director references',()=>{
 const skills=readdirSync(join(root,'skills'));assert.equal(skills.length,16);
 for(const name of skills.filter(n=>n!=='film-director')){
  const source=readFileSync(join(root,'skills',name,'SKILL.md'),'utf8');
  assert.ok(source.includes('name: '+name));
  const expected=source.replace(/^---\n[\s\S]*?\n---\n+/,'').replaceAll('../film-director/assets/','../../assets/').replaceAll('../film-director/references/','../').replaceAll('skills/film-director/scripts/validate-manifest.mjs','../../scripts/validate-manifest.mjs').replaceAll('skills/film-director/scripts/validate_manifest.py','../../scripts/validate_manifest.py')+'\n\nPaths in this role are relative to this file; the director skill root is two levels above.\n';
  assert.equal(readFileSync(join(root,'skills/film-director/references/roles',name+'.md'),'utf8'),expected,name);
 }
});
test('director and bundled references resolve local Markdown links',()=>{
 const base=join(root,'skills/film-director');
 function walk(dir){for(const entry of readdirSync(dir,{withFileTypes:true})){
  const path=join(dir,entry.name);if(entry.isDirectory())walk(path);
  else if(path.endsWith('.md'))for(const [,href] of readFileSync(path,'utf8').matchAll(/\]\(([^)]+)\)/g)){
   if(!href.startsWith('https:')&&!href.startsWith('#'))assert.ok(existsSync(resolve(dirname(path),href.split('#')[0])),path+': '+href);
  }
 }}walk(base);
});
