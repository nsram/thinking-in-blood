"""Independent checks for the worked examples, using only the Python standard library."""
from itertools import combinations,product
from fractions import Fraction
from math import comb
from statistics import mean
from functools import lru_cache

def split_loss(points):
    return sum((x-mean(points))**2 for x in points)
xs=list(map(Fraction,[0,3,5,7,9]))
assert [split_loss(xs[:i])+split_loss(xs[i:]) for i in range(1,len(xs))]==[20,Fraction(25,2),Fraction(44,3),Fraction(107,4)]
for x in range(9):
    pts=list(map(Fraction,[0,x,8]))
    assert (split_loss(pts[1:])<=split_loss(pts[:2]))==(x>=4)
for n in range(3):
    assert 0<=max(0,n-1)<=2 and 0<=min(2,n+1)<=2

@lru_cache(None)
def count(n,k):
    if k==n or not k: return 1
    return count(n-1,k-1)+count(n-1,k)
assert count(20,10)==comb(20,10)==184756
assert count.cache_info().misses==120
assert 2*count(20,10)-1==369511

def peaks(xs):
    r=[];i=0
    for x in xs:
        if len(r)<3:r.append(x)
        else:r[i]=x;i=(i+1)%3
        yield max(r)
for n in range(8):
    for xs in product([-3,-1,0,3],repeat=n):
        assert list(peaks(xs))==[max(xs[max(0,i-2):i+1]) for i in range(n)]
idx=0
for d in range(100):
    for r in range(d+1):
        assert d*(d+1)//2+r==idx
        idx+=1

# Derive every schedule from positions occupied by clerk A, independent of the Blood recursion.
words={''.join('A' if i in positions else 'B' for i in range(6)) for positions in combinations(range(6),3)}
prefixes={s[:n] for s in words for n in range(7)}
assert [sum(len(p)==n for p in prefixes) for n in range(7)]==[1,2,4,8,14,20,20]
def issued(p,early):
    # Each confirmation requires an earlier successful check. Find check and mark times.
    seen=set();sold=False;confirmed=set()
    for pos,c in enumerate(p):
        k=p[:pos].count(c)
        if k==0:
            if not sold:seen.add(c)
        if k==1 and c in seen and (not early or not sold):
            confirmed.add(c)
            if early:sold=True
        if k==2 and c in confirmed:sold=True
    return len(confirmed)
assert sum(issued(s,False)>1 for s in words)==18
assert all(issued(p,True)<=1 for p in prefixes)
assert all(issued(s,True)==1 for s in words)
print('Splits, transitions, memoization, windows, ranks and booking schedules passed.')
