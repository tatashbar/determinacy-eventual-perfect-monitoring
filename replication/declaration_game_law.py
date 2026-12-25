#!/usr/bin/env python3
"""Exact finite regressions for selected lemmas, NOT a formal proof of the theorem."""
def check(ok):
    if not ok:
        raise AssertionError("Failed exact regression")

from fractions import Fraction as F
from itertools import product
from collections import defaultdict

# Alternating binary actions with rolling, nonimmediate observation. We test
# the frozen-table conditional-likelihood identity in both orientations.
HORIZON = 9
GRID = (F(0), F(1,4), F(1,2), F(3,4), F(1))

def rho(t): return max(0,t-3)
def own(h, player): return tuple(a for i,a in enumerate(h) if i % 2 == player)
def info(h, player): return (h[:rho(len(h))], own(h,player))

def seed_of(s, t, atoms, maxmoves, decls):
    # A deterministic adaptive pure declaring policy. Depends exclusively
    # on previous auxiliary transcript and current max observation atom.
    z=s+3*t+sum((j+1)*a for j,a in enumerate(maxmoves))
    for n,at in enumerate(atoms):
        if at is not None: z+=(n+1)*(sum(at[0])+2*sum(at[1]))
    z+=sum((t+1)*(seed+1) for t,seed in decls)
    return z%len(GRID)

def tab_prob(t, seed, atom):
    # Finite parameterized table; may contain exact zero-probability rows.
    return GRID[(seed+t+sum(atom[0])+2*sum(atom[1]))%len(GRID)]

# Transcript = (max observations at each group, declared tables, max moves).
# Max moves indexed by their physical position, omitted from list if inactive.
EMPTY=((),(),())

def declare(s, atom, tr, ma):
    obs,dec,mm=tr
    obs=obs+(atom,)
    due=[t for t in range(HORIZON) if t%2!=ma and rho(t)==s]
    new=list(dec)
    for t in due:
        new.append((t,seed_of(s,t,obs,mm,tuple(new))))
    return (obs,tuple(new),mm)

def max_act(s,tr):
    obs,dec,mm=tr
    cur=obs[-1]
    # Fixed pure max policy explicitly reacts to table declarations.
    return (s+sum(mm)+sum(cur[0])+sum(cur[1])+sum(k for _,k in dec))%2

def replay(h,ma):
    tr=EMPTY
    for s,a in enumerate(h):
        tr=declare(s,info(h[:s],ma) if s%2==ma else None,tr,ma)
        if s%2==ma: tr=(tr[0],tr[1],tr[2]+(a,))
    return tr

def actual_min_prob(h,ma):
    t=len(h); s=rho(t)
    # Original minimizer reconstructs declaration solely from known prefix
    # length rho(t), not max's actual move at the commitment group s.
    known=h[:s]
    tr=declare(s,info(known,ma) if s%2==ma else None,replay(known,ma),ma)
    seed=dict(tr[1])[t]
    return tab_prob(t,seed,info(h,1-ma))

def original_law(ma):
    law={():F(1)}
    for s in range(HORIZON):
        out=defaultdict(F)
        for h,w in law.items():
            if s%2==ma:
                tr=declare(s,info(h,ma),replay(h,ma),ma)
                out[h+(max_act(s,tr),)]+=w
            else:
                p=actual_min_prob(h,ma)
                out[h+(0,)]+=w*(1-p); out[h+(1,)]+=w*p
        law={h:w for h,w in out.items() if w}
    return law

def frozen_fiber(s,tr,ma):
    obs,dec,mm=tr; tabs=dict(dec); out={}
    for h in product((0,1),repeat=s):
        if own(h,ma)!=mm: continue
        if any(a is not None and a!=info(h[:t],ma) for t,a in enumerate(obs)): continue
        w=F(1)
        for t in range(s):
            if t%2!=ma:
                p=tab_prob(t,tabs[t],info(h[:t],1-ma))
                w*=p if h[t] else 1-p
        if w: out[h]=w
    return out

def surrogate_law(ma):
    # Propagate ONLY auxiliary transcripts, using conditional frozen law.
    law={EMPTY:F(1)}
    for s in range(HORIZON):
        out=defaultdict(F)
        for tr,mass in law.items():
            if s%2==ma:
                fiber=frozen_fiber(s,tr,ma); z=sum(fiber.values())
                check(z>0)
                atoms=defaultdict(F)
                for h,w in fiber.items(): atoms[info(h,ma)]+=w/z
            else:
                atoms={None:F(1)}
            for atom,p in atoms.items():
                z=declare(s,atom,tr,ma)
                if s%2==ma: z=(z[0],z[1],z[2]+(max_act(s,z),))
                out[z]+=mass*p
        law=dict(out)
    # The last physical actions may not be disclosed at the finite horizon.
    # Compare their conditional physical laws on the terminal transcript fiber.
    projected=defaultdict(F)
    for tr,mass in law.items():
        fiber=frozen_fiber(HORIZON,tr,ma); z=sum(fiber.values()); check(z>0)
        for h,w in fiber.items(): projected[h]+=mass*w/z
    return dict(projected)

for max_player in (0,1):
    u=original_law(max_player); v=surrogate_law(max_player)
    check(u==v and sum(u.values())==1)
    # Three-valued arbitrary finite-prefix payoff; check exact expectation.
    payoff=lambda h:F((sum(h)+h[1]*h[-1])%3,2)
    expectation=sum(p*payoff(h) for h,p in u.items())
    check(expectation==sum(p*payoff(h) for h,p in v.items()))
    print(f'PASS frozen conditional law orientation {max_player}: {len(u)} positive histories; E ternary={expectation}')

# Zero own reach is not required to constrain behavior at unreachable rows.
# Under x the second row is never visited; rounded Q can reach it with delta
# and choose an arbitrary different action there. The full law TV is delta.
delta=F(1,19)
x={(0,0):F(1)}
q={(0,0):1-delta,(1,1):delta}
check(sum(abs(x.get(h,0)-q.get(h,0)) for h in set(x)|set(q))/2==delta)
print('PASS null-row rounding: exact total variation',delta)

# Fair-stop negative control: win/lose fair bit, perpetual 1/2. For a late
# stop the USC upper cap on success approaches 1/2; exact illustrative bound.
for e in (F(1,10),F(1,100),F(1,1000)):
    check((F(1,2)+e)/2==F(1,4)+e/2)
print('PASS three-valued USC-minorant arithmetic; limiting upper bound 1/4 vs actual 1/2')

print('These finite exact regressions do not certify infinite determinacy; manuscript provides analytic proof.')
