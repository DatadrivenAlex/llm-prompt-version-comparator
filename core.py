import math

def calculate(data):
    direction=data.get('direction','higher')
    if direction not in ('higher','lower'): raise ValueError('direction must be higher or lower')
    seen=set(); pairs=[]; missing=[]; groups={}
    for row in data['rows']:
        ident=row['id']; group=row['slice']
        if not isinstance(ident,str) or not ident or ident in seen or not isinstance(group,str) or not group: raise ValueError('unique id and slice required')
        seen.add(ident); a=row.get('baseline'); b=row.get('candidate')
        for value in (a,b):
            if value is not None and (isinstance(value,bool) or not isinstance(value,(int,float)) or not math.isfinite(value)): raise ValueError('scores must be finite')
        if a is None or b is None: missing.append(ident); continue
        delta=(b-a)*(1 if direction=='higher' else -1)
        pairs.append({'id':ident,'slice':group,'improvement':delta})
        groups.setdefault(group,[]).append(delta)
    return {'paired_count':len(pairs),'missing_ids':missing,'mean_improvement':sum(p['improvement'] for p in pairs)/len(pairs) if pairs else None,'slices':{g:{'count':len(v),'mean_improvement':sum(v)/len(v)} for g,v in sorted(groups.items())},'pairs':pairs}
