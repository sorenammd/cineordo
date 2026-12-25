"""Check only the vocabulary in the bundled schema, without dependencies."""
SUPPORTED={'$schema','$id','title','type','properties','required','additionalProperties','items','minItems','minLength','minimum','enum','const'}
def check_schema(value,schema):
    errors=[]
    def vocabulary(s):
        unknown=set(s)-SUPPORTED
        if unknown:raise ValueError('Unsupported bundled schema keyword: '+', '.join(sorted(unknown)))
        for child in s.get('properties',{}).values():vocabulary(child)
        if 'items' in s:vocabulary(s['items'])
    vocabulary(schema)
    def matches(v,t):
        return {'null':v is None,'array':isinstance(v,list),'object':isinstance(v,dict),'integer':type(v) is int and abs(v)<=2**53-1,'string':isinstance(v,str),'boolean':type(v) is bool,'number':type(v) in (int,float)}.get(t,False)
    def visit(v,s,path):
        def err(message):errors.append('schema '+path+': '+message)
        types=s.get('type',[]);types=[types] if isinstance(types,str) else types
        if types and not any(matches(v,t) for t in types):err('expected '+str(types));return
        if 'const' in s and (type(v)!=type(s['const']) or v!=s['const']):err('unexpected constant')
        if 'enum' in s and not any(type(v)==type(x) and v==x for x in s['enum']):err('value outside enum')
        if isinstance(v,str) and len(v)<s.get('minLength',0):err('string shorter than minLength')
        if type(v) in (int,float) and 'minimum' in s and v<s['minimum']:err('number below minimum')
        if isinstance(v,list):
            if len(v)<s.get('minItems',0):err('array shorter than minItems')
            if 'items' in s:
                for i,x in enumerate(v):visit(x,s['items'],path+'.'+str(i))
        elif isinstance(v,dict):
            for key in s.get('required',[]):
                if key not in v:err('missing '+key)
            for key,x in v.items():
                if key in s.get('properties',{}):visit(x,s['properties'][key],path+'.'+key)
                elif s.get('additionalProperties') is False:err('unknown property '+key)
    visit(value,schema,'$')
    return errors
