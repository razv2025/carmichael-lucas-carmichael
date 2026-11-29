import sys, gzip, re
from math import prod
from collections import Counter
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
pc={}
seen=set(); cnt=Counter(); prev=0; rows=0; mn=None; mx=0; maxp=0
with gzip.open(sys.argv[1],'rt') as f:
    next(f)
    for line in f:
        c=line.rstrip('\n').split('\t'); n=int(c[5]); ps=[int(x) for x in c[6].split()]
        assert len(ps)==len(set(ps))==int(c[1]) and prod(ps)==n
        for p in ps:
            if p not in pc: pc[p]=isprime(p)
            assert pc[p]
        t=[]
        for p in ps:
            r=n%(p*p-1)
            if r==p: t.append(p)
            else: assert r==1
        assert t and sorted(t)==sorted(int(x) for x in re.split('[ .,]',c[2]))
        assert n>prev; prev=n; assert n not in seen; seen.add(n)
        cnt[len(t)]+=1; rows+=1; mn=mn or n; mx=n; maxp=max(maxp,ps[-1] if ps==sorted(ps) else max(ps))
print('rows',rows,'distinct',len(seen),'by type-p count',dict(cnt))
print('smallest',mn,'largest digits',len(str(mx)),'all >1e30',mn>10**30,'distinct primes used',len(pc),'max prime',maxp)
