// Only the vocabulary used by the bundled schema; not a general JSON Schema engine.
import { isDeepStrictEqual } from 'node:util';
const supported=new Set(['$schema','$id','title','type','properties','required','additionalProperties','items','minItems','minLength','minimum','enum','const']);
export function checkSchema(value, schema) {
 const errors=[];
 function vocabulary(s){
  for(const key of Object.keys(s))if(!supported.has(key))throw new Error('Unsupported bundled schema keyword: '+key);
  for(const child of Object.values(s.properties??{}))vocabulary(child);
  if(s.items)vocabulary(s.items);
 }
 vocabulary(schema);
 const matches=(v,t)=>t==='null'?v===null:t==='array'?Array.isArray(v):t==='object'?v!==null&&typeof v==='object'&&!Array.isArray(v):t==='integer'?Number.isSafeInteger(v):typeof v===t;
 function visit(v,s,path){
  const err=message=>errors.push('schema '+path+': '+message);
  if(s.type&&![s.type].flat().some(t=>matches(v,t))){err('expected '+s.type);return;}
  if('const' in s&&!isDeepStrictEqual(v,s.const))err('unexpected constant');
  if(s.enum&&!s.enum.some(x=>isDeepStrictEqual(x,v)))err('value outside enum');
  if(typeof v==='string'&&s.minLength!==undefined&&[...v].length<s.minLength)err('string shorter than minLength');
  if(typeof v==='number'&&s.minimum!==undefined&&v<s.minimum)err('number below minimum');
  if(Array.isArray(v)){
   if(s.minItems!==undefined&&v.length<s.minItems)err('array shorter than minItems');
   if(s.items)v.forEach((x,i)=>visit(x,s.items,path+'.'+i));
  }else if(v!==null&&typeof v==='object'){
   for(const key of s.required??[])if(!Object.hasOwn(v,key))err('missing '+key);
   for(const [key,x] of Object.entries(v)){
    if(Object.hasOwn(s.properties??{},key))visit(x,s.properties[key],path+'.'+key);
    else if(s.additionalProperties===false)err('unknown property '+key);
   }
  }
 }
 visit(value,schema,'$');return errors;
}
