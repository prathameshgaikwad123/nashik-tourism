# python3 dot2/notes.py : nobody here can listen, so look for wrong notes instead. Lists semitone clashes between parts and notes outside the key of score.py (beats). Tension on purpose (the lost scene, the trip at 15.7) is fine; anything in the grooves is not.
import score as s,numpy as np
N='C C# D Eb E F F# G Ab A Bb B'.split();ev=[(b,b+l,q,k) for k,L in s.T.items() for b,l,q,v in L];o={}
for x in np.arange(0,max(e[1] for e in ev),.125):
    on=[e for e in ev if e[0]<=x+1e-6<e[1]-.02]
    for i,a in enumerate(on):
        for c in on[i+1:]:
            if abs(a[2]-c[2])%12 in(1,11) and a[3]!=c[3]:o.setdefault((*sorted((a[3],c[3])),N[min(a[2],c[2])%12],N[max(a[2],c[2])%12]),[]).append(round(float(x),2))
for k,v in sorted(o.items(),key=lambda z:z[1][0]):print(*k,v[:12])
print('outside G major:',sorted({(round(b,2),k,N[q%12]) for k,L in s.T.items() for b,l,q,v in L if q%12 not in(0,2,4,6,7,9,11)}))
