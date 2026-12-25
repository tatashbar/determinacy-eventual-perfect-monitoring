"""Rational example for the continuous response map, Section 5.

The opponent chooses c at date zero with probability p and d at date
one with probability q, independently. The responder chooses a before
seeing c, then b after seeing a,c. A pure plan has one initial bit and
a continuation bit at each of four cells. Check the law on all histories
for a family of opponent policies, including zero rows.
"""
from fractions import Fraction as F
from itertools import product
from collections import defaultdict

def check(value, label):
    if not value:
        raise AssertionError(label)

def bern(x, bit):
    return x if bit else 1-x

bits = (0,1)
plans = tuple(product(bits, repeat=5))
histories = tuple(product(bits, repeat=4))
mesh, noise = F(1,4), F(1,23)

def rounded(x):
    grids = [F(k,4) for k in range(5)]
    weights = [max(F(0),mesh-abs(x-q)) for q in grids]
    norm = sum(weights)
    check(norm > 0,'positive normalizer')
    return {q:w/norm for q,w in zip(grids,weights) if w}

def select(r,s):
    # Choose a most likely first bit and guess the second bit if the
    # first guess was right. Off the winning branch the choice is free.
    a = int(r >= F(1,2))
    return (a,)+tuple(int(s>=F(1,2)) if i==c else int(r<s)
                      for i,c in product(bits,repeat=2))

def law(plan,p,q):
    out={}
    for a,c,b,d in histories:
        out[a,c,b,d]=bern(p,c)*bern(q,d)*int(plan[0]==a and plan[1+2*a+c]==b)
    return out

def payoff(dist):
    return sum(m for (a,c,b,d),m in dist.items() if a==c and b==d)

def example(p,q):
    mixture=defaultdict(F)
    before=F(0)
    for r,wr in rounded(p).items():
        for s,ws in rounded(q).items():
            plan=select(r,s)
            honest=law(plan,p,q)
            comparison=law(plan,r,s)
            check(payoff(comparison)==max(r,1-r)*max(s,1-s),'rounded payoff')
            tv=sum(abs(honest[h]-comparison[h]) for h in histories)/2
            check(tv<=abs(r-p)+abs(s-q)<2*mesh,'whole-play coupling')
            mixture[plan]+=(1-noise)*wr*ws
            before+=wr*ws*payoff(honest)
    for plan in plans:
        mixture[plan]+=noise/len(plans)
    check(sum(mixture.values())==1,'mixture mass')
    start={a:sum(m for plan,m in mixture.items() if plan[0]==a) for a in bits}
    check(min(start.values())>0,'root smoothing')
    behavioral={}
    for a,c,b,d in histories:
        joint=sum(m for plan,m in mixture.items()
                  if plan[0]==a and plan[1+2*a+c]==b)
        conditional=joint/start[a]
        check(0<conditional<1,'conditional support')
        behavioral[a,c,b,d]=start[a]*bern(p,c)*conditional*bern(q,d)
    actual=defaultdict(F)
    for plan,m in mixture.items():
        for h,prob in law(plan,p,q).items():
            actual[h]+=m*prob
    check(behavioral==actual,'behavioral telescope')
    check(payoff(behavioral)>=before-noise,'one root mixture loss')

if __name__=='__main__':
    for p,q in product([F(k,12) for k in range(13)],repeat=2):
        example(p,q)
    print("PASS  Continuous rounding, full-support mixture and behavioral ratios on 169 input pairs.")
