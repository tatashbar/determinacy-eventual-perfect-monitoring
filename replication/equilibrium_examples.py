"""Exact local identities for the examples in Sections 14 and 16."""
from fractions import Fraction as F
from itertools import product

bits = (0, 1)
half = F(1, 2)

def check(truth, context):
    if not truth:
        raise AssertionError(context)

def guesses():
    # The even-date guesser may remember their own previous guess and
    # all previous signals. Freeze these in each pure response. Only the
    # early release makes the *current* odd-date bit available in time.
    for first, second in product(bits, repeat=2):
        early = first == second
        if early:
            copy = (0, 1)
            check(all(copy[bit] == bit for bit in bits), "copy")
        else:
            for guess in bits:
                eps = [F(bit == guess)-half for bit in bits]
                check(sum(eps)/2 == 0 and sum(e*e for e in eps)/2 == F(1,4),
                      "conditional centered guess moments")
    # Entry table gives the second player's payoff under the mode guarantees.
    entries = [[F(first == second) for second in bits] for first in bits]
    for a in bits:
        check(entries[a][a] == 1 and entries[1-a][a] == 0, "mode control")
        check(sum(entries[a])/2 == half, "against fair second bit")
        check(sum(row[a] for row in entries)/2 == half, "against fair first bit")
    print("PASS  History-dependent release. Mixed value = 1/2. Deterministic record regret = 1.")

def prefix():
    # Column 0 means append only zeros after any prescribed finite prefix.
    # Column 1 means append only ones. Rows are Left and Right.
    u = [[F(0), F(0)], [F(0), F(1)]]
    benchmark = max(row[0] for row in u)
    compliance = sum(row[1] for row in u)/2
    deviating = max(row[1] for row in u)
    check(benchmark == 0 and compliance >= benchmark, "prefix guarantee")
    check(deviating-compliance == half, "actual regret")
    for baseline, alternative in [(half, F(0)), (half, F(1))]:
        check(alternative <= 2*baseline, "bounded density")
    print("PASS  Every finite prefix benchmark = 0. Actual unilateral gain = 1/2.")

if __name__ == "__main__":
    guesses()
    prefix()
