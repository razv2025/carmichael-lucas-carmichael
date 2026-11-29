import sys, re
from math import prod
def isprime(n):
    if n<2: return False
    for q in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n%q==0: return n==q
    d=n-1; s=0
    while d%2==0: d//=2; s+=1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        x=pow(a,d,n)
        if x in (1,n-1): continue
        for _ in range(s-1):
            x=x*x%n
            if x==n-1: break
        else: return False
    return True
def check(k, ps):
    assert ps==sorted(set(ps)) and len(ps)==len(set(ps)), "distinct/sorted"
    assert all(isprime(p) for p in ps), "prime"
    assert prod(ps)==k, "product"
    t=[]
    for p in ps:
        m=p*p-1
        if k%m==p: t.append(p)
        else: assert k%m==1, ("not order 2 at",p)
    return t
for fn in sys.argv[1:]:
    part=None; res={}
    for line in open(fn):
        line=line.strip()
        if not line: continue
        if line.startswith('#'):
            m=re.match(r'# Part (\d+):',line)
            if m and not res.get(('hdr',m.group(1))): part=m.group(1)
            continue
        f=line.split(); k=int(f[0]); typ=[] if f[2]=='-' else [int(x) for x in re.split('[.,]',f[2])]
        ps=[int(x) for x in f[3:]]
        t=check(k,ps); assert t==sorted(typ), (k,t,typ)
        if not abs(len(str(k))-1-float(f[1]))<1.0: print('  LOG10 MISMATCH', len(str(k)), f[1], str(k)[:10])
        res.setdefault(part,[]).append((k,t,ps))
    print(fn)
    for part,L in res.items():
        L.sort()
        from collections import Counter
        print(' part',part,'n=',len(L),'type-p counts',dict(Counter(len(t) for _,t,_ in L)),
              'div5',sum(k%5==0 for k,_,_ in L),'div7',sum(k%7==0 for k,_,_ in L),
              'distinct',len({k for k,_,_ in L}))
        k,t,ps=L[0]; print('   smallest: digits',len(str(k)),'omega',len(ps),'type-p',t,'approx %s.%se%d'%(str(k)[0],str(k)[1:3],len(str(k))-1), 'min k>1e30:',k>10**30)
        if len(L)==1 or part in('3','4'): 
            for k,t,ps in L[:1]: print('   ',str(k)[:12],'...',len(str(k)),'digits', len(ps),'primes',t)
