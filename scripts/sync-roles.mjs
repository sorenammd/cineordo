import {mkdirSync,readdirSync,readFileSync,writeFileSync,copyFileSync} from 'node:fs';
import {fileURLToPath} from 'node:url';
import {dirname,join,resolve} from 'node:path';
const root=resolve(dirname(fileURLToPath(import.meta.url)),'..'),skills=join(root,'skills'),director=join(skills,'film-director'),roles=join(director,'references','roles');
mkdirSync(roles,{recursive:true});
for(const name of readdirSync(skills).filter(x=>x.startsWith('film-')&&x!=='film-director').sort()){
 let body=readFileSync(join(skills,name,'SKILL.md'),'utf8').replace(/^---\n[\s\S]*?\n---\n+/,'').replaceAll('../film-director/assets/','../../assets/').replaceAll('../film-director/references/','../').replaceAll('skills/film-director/scripts/validate-manifest.mjs','../../scripts/validate-manifest.mjs').replaceAll('skills/film-director/scripts/validate_manifest.py','../../scripts/validate_manifest.py');
 body+='\n\nPaths in this role are relative to this file; the director skill root is two levels above.\n';
 writeFileSync(join(roles,name+'.md'),body);
}
copyFileSync(join(root,'LICENSE'),join(director,'LICENSE'));
