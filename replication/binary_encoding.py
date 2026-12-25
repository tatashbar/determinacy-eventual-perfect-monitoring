"""Exact tests of the correction inequalities in the binary reduction."""
from fractions import Fraction as F
from itertools import product
from math import prod

def check(ok, text):
    if not ok:
        raise AssertionError(text)

# Three players with three ordinary actions, encoded 00, 01 and 10.
# 11 is invalid. Each row is the law of a two-bit word.
valid = range(3)
codes = range(4)
players = range(3)
laws = [tuple(F(x, 12) for x in counts)
        for counts in [(2, 5, 4, 1), (3, 4, 3, 2), (4, 3, 2, 3)]]
check(all(sum(law) == 1 for law in laws), "probability")
events = list(product(codes, repeat=3))
def weights(w):
    return prod(laws[i][w[i]] for i in players)
def change(w, i, a):
    return w[:i] + (a,) + w[i+1:]
def repair(w):
    return tuple(x if x<3 else 0 for x in w)
def outcome(w,i):
    if 3 in w:
        return F(w[i] != 3)
    # Binary original objective with cyclic interaction.
    won = ((w[i]-w[(i+1)%3]+w[(i+2)%3])%3 == i)
    return F(1+int(won), 2)
def mean(fun):
    return sum(weights(w)*fun(w) for w in events)
delta = F(0)
corrected = F(0)
for i in players:
    B = mean(lambda w: outcome(w,i))
    V = mean(lambda w: outcome(repair(w),i))
    own = mean(lambda w: outcome(change(w,i,repair(w)[i]),i))
    check(own-B >= laws[i][3]/2, "unilateral correction")
    delta = max(delta, max(mean(lambda w: outcome(change(w,i,a),i))
                           for a in codes) - B)
    for a in valid:
        pay = mean(lambda w: outcome(change(repair(w),i,a),i))
        for w in events:
            check(outcome(change(w,i,a),i) >= outcome(change(repair(w),i,a),i),
                  "valid deviation domination")
        corrected = max(corrected, 2*(pay - V))
    check(V >= B - F(1,2)*mean(lambda w: int(3 in w)), "repair loss")
check(mean(lambda w: int(3 in w)) <= 6*delta, "invalid event bound")
check(corrected <= 8*delta, "three-player regret bound")
print("PASS  Binary correction on 64 word profiles. Coded regret =",delta,
      "and original corrected regret =",corrected)
