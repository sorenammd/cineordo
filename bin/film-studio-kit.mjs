#!/usr/bin/env node
import { cpSync, existsSync, lstatSync, mkdirSync, readFileSync, realpathSync, readdirSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { dirname, join, resolve } from 'node:path';
import { homedir } from 'node:os';
import { validate } from '../skills/film-director/scripts/validate-manifest.mjs';

const root = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const version = JSON.parse(readFileSync(join(root, 'package.json'), 'utf8')).version;
const help = `Film Studio Kit ${version}
Usage:
  film-studio-kit install <claude-code|antigravity|codex> [--project DIR | --global] [--dry-run]
  film-studio-kit validate MANIFEST.json
  film-studio-kit --version
Installs one self-contained director skill with 15 specialist roles.
No Python, dependencies, network or postinstall scripts are needed.
`;
function error(message) { throw new Error(message); }
function exists(path) { try { lstatSync(path); return true; } catch(e) { if(e.code==='ENOENT') return false; throw e; } }
function main(args) {
  if(!args.length || args.includes('--help') || args.includes('-h')) { console.log(help); return 0; }
  if(args.length===1 && args[0]==='--version') { console.log(version); return 0; }
  if(args[0]==='validate' && args.length===2) {
    const problems=validate(JSON.parse(readFileSync(resolve(args[1]),'utf8')));
    if(problems.length){ console.error('FAIL\n- '+problems.join('\n- ')); return 1; }
    console.log('PASS: bundled structure and semantic checks. Creative, rights, assets and authorization require separate review.');return 0;
  }
  const [cmd, target, ...flags] = args;
  if(cmd!=='install' || !['claude-code','antigravity','codex'].includes(target)) error('Invalid command or target. See --help.');
  let project, global=false, dryRun=false;
  for(let i=0;i<flags.length;i++){
    const f=flags[i];
    if(f==='--project' && project===undefined && flags[i+1] && !flags[i+1].startsWith('--')) project=flags[++i];
    else if(f==='--global' && !global)global=true;
    else if(f==='--dry-run' && !dryRun)dryRun=true;
    else error('Invalid or repeated option: '+f);
  }
  if(global && project!==undefined)error('--global and --project are mutually exclusive');
  const base=realpathSync(global?homedir():resolve(project??process.cwd()));
  if(!lstatSync(base).isDirectory())error('Project must be an existing directory');
  // Prevent writes through existing symlinked customization directories.
  const parts=[target==='claude-code'?'.claude':'.agents','skills'];
  let dir=base;
  for(const part of parts){dir=join(dir,part);if(exists(dir)&&(!lstatSync(dir).isDirectory()||lstatSync(dir).isSymbolicLink()))error('Refusing non-directory or symlink: '+dir);}
  const dest=join(dir,'film-director');
  if(exists(dest))error('Refusing to overwrite: '+dest);
  if(dryRun){console.log('Would install '+dest);return 0;}
  const source=join(root,'skills','film-director');
  function checkSource(path){
    const stat=lstatSync(path);
    if(stat.isSymbolicLink())error('Refusing source symlink: '+path);
    if(stat.isDirectory())for(const entry of readdirSync(path))checkSource(join(path,entry));
    else if(!stat.isFile())error('Refusing non-file source: '+path);
  }
  checkSource(source);
  mkdirSync(dir,{recursive:true});
  cpSync(source,dest,{recursive:true,force:false,errorOnExist:true,filter:src=>!src.includes('__pycache__')&&!src.endsWith('.pyc')});
  console.log('Installed '+dest+'\nStart a new agent session and request film-director.');return 0;
}
try {process.exitCode=main(process.argv.slice(2));}catch(e){console.error('ERROR: '+e.message);process.exitCode=1;}
