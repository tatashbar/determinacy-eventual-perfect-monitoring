#!/usr/bin/env python3
"""Exact finite checks. The accompanying proofs explain the infinite scope."""
from fractions import Fraction as F
from itertools import product

ZERO, ONE, HALF = F(0), F(1), F(1, 2)
BITS = (0, 1)


def check(condition, label):
    if not condition:
        raise AssertionError(label)


def dot(x, y):
    check(len(x) == len(y), "dimension")
    return sum((a * b for a, b in zip(x, y)), ZERO)


def bern(prob, bit):
    return prob if bit else ONE - prob


def mixture_certificate():
    """Nontrivial signed scores, nonnegative caps, unnormalised polar tests."""
    q = (F(3, 8), F(5, 8))
    t = (F(1, 2), F(3, 8))
    # Each vertex is (own prior p, opposing-type promise b).
    e0, e1 = (ONE, ZERO), (ZERO, ONE)
    parts = (
        ((F(1, 8), F(3, 8)), (F(1, 4), F(1, 8)),
         ((-ONE, ONE), (ONE, ZERO)),
         ((e0, (HALF, HALF)), (e1, e0))),
        ((F(1, 4), F(1, 4)), (F(1, 4), F(1, 4)),
         ((-ONE, F(2)), (-ONE, F(2))),
         ((e0, e0), (e1, e0))),
    )
    for i in BITS:
        check(sum(qm[i] for qm, _, _, _ in parts) == q[i], "split prior")
        check(sum(tm[i] for _, tm, _, _ in parts) <= t[i], "cap")
        check(sum(dot(m[i], qm) for qm, _, m, _ in parts) <= t[i], "score")
    for qm, tm, matrix, vertices in parts:
        check(min(qm + tm) >= 0, "nonnegative prior and prices")
        for p, b in vertices:
            check(dot(qm, b) <= dot(p, tm), "polar on a vertex")
            check(dot(q, b) <= dot(p, t), "joint test on a vertex")
    # Example with a genuine strict test, using the signed calibration formula.
    p, r = (F(2, 5), F(3, 5)), (F(2, 3), F(1, 3))
    gap = dot(q, r) - dot(p, t)
    check(gap > 0, "positive test gap")
    m = tuple(tuple(t[i] + r[j] - dot(p, t) for j in BITS) for i in BITS)
    for j in BITS:
        check(dot(p, (m[0][j], m[1][j])) == r[j], "row mixture")
    for i in BITS:
        check(dot(m[i], q) == t[i] + gap, "column mixture")
    print("PASS  Signed scores and two polar pieces. Strict test gap =", gap)


def delayed_transfer():
    """Compare actual and augmented laws on every deterministic opponent plan."""
    # At lag 3 the time-2 player cannot see b, the time-3 player sees a.
    # a,d are chosen by the adversary and b,e by the policy under test.
    # Adversary plans below even include the extra ability to see b at time 2.
    q = (F(3, 5), F(2, 5))
    pieces = ((F(1, 5), F(3, 10)), (F(1, 4), F(1, 4)))
    proxy = tuple(sum(piece[b] for piece in pieces) for b in BITS)
    check(sum(proxy) == ONE and proxy != q, "nontrivial change of prior")
    # Probability of e=1 given latent label, now visible a, and remembered b.
    kernel = lambda label, a, b: F(1 + 4 * label + 2 * a + b, 10)
    tested = 0
    for plan in product(BITS, repeat=5):
        a = plan[0]
        mass, kept, proxy_mass = ZERO, ZERO, ZERO
        for b, e in product(BITS, repeat=2):
            d = plan[1 + 2 * a + b]
            check(d in BITS, "adversary")
            # In the real game e is chosen without observing d or the label.
            weights = [pieces[l][b] * bern(kernel(l, a, b), e) for l in BITS]
            real = q[b] * sum(weights) / proxy[b]
            survival = min(ONE, proxy[b] / q[b])
            mass += real
            proxy_mass += sum(weights)
            for label in BITS:
                posterior = weights[label] / sum(weights)
                actual = real * survival * posterior
                ideal = min(q[b], proxy[b]) * (pieces[label][b] / proxy[b])
                ideal *= bern(kernel(label, a, b), e)
                check(actual == ideal, "posterior branch identity")
                check(actual <= weights[label], "survival submeasure")
                kept += actual
                tested += 1
        check(mass == proxy_mass == ONE, "full law")
        check(ONE - kept == sum(max(ZERO, q[b] - proxy[b]) for b in BITS),
              "exact probability removed")
    print("PASS  Delayed posterior identity on", tested,
          "labelled atoms. Removed mass =", ONE - kept)


def likelihood_check():
    """Check weak-transform proof components on a finite adaptive tree."""
    n = 8
    # f and g give likelihood ratios against a uniform reference. Each player
    # uses the preceding bit and time. A finite block may have internal signals.
    data = []
    for path in product(BITS, repeat=n):
        f, g = ONE, ONE
        records = [(f, g)]
        for i, bit in enumerate(path):
            alt = F(1 + (3*i + (path[i-1] if i else 0)) % 6, 7)
            multiplier = 2 * bern(alt, bit)
            if i % 2:
                g *= multiplier
            else:
                f *= multiplier
            records.append((f, g))
        data.append(records)

    def mean(values):
        return sum(values, ZERO) / len(data)

    check(mean(row[-1][0] * row[-1][1] for row in data) == ONE,
          "product orthogonality")
    beta = F(3, 7)
    gamma = F(2, 5)
    # Bounded likelihood scores F and G on a second, nonuniform reference
    # induced by mixing the two plans of each player independently.
    cov, abs_cov, distance, total = ZERO, ZERO, ZERO, ZERO
    for row in data:
        f, g = row[-1]
        a, b = 1-beta+beta*f, 1-gamma+gamma*g
        x, y = beta*f/a, gamma*g/b
        prob = a * b / len(data)
        total += prob
        cov += prob * (x-beta) * (y-beta)
        abs_cov += prob * (x-beta) * abs(y-beta)
        distance += prob * abs(x-y)
    check(total == ONE and cov == ZERO, "posterior orthogonality")
    check(abs_cov <= distance / 2, "one-sided covariance")

    delta = mean(abs(row[-1][0] - row[-1][1]) for row in data)
    for threshold in map(F, ("1/5", "2/3", "1", "3", "9", "20")):
        hits, crossing, energy = [], [], []
        for row in data:
            D = [f-g for f, g in row]
            hit = next((k for k in range(1, n+1) if abs(D[k]) > threshold), n+1)
            hits.append(int(hit <= n))
            crossing.append(abs(D[hit] - D[hit-1]) if hit <= n else ZERO)
            energy.append(sum((D[k]-D[k-1])**2 for k in range(1, hit)))
            check(sum(D[k]-D[k-1] for k in range(1, n+1, 2)) == row[-1][0]-1,
                  "predictable transform")
        check(threshold * mean(hits) <= delta, "first hit")
        check(mean(crossing) <= 2 * delta, "crossing increment")
        check(mean(energy) <= 6 * threshold * delta, "stopped energy")
    print("PASS  Likelihood, covariance and stopping estimates on",
          len(data), "adaptive paths.")


def rolling_example():
    """Lag >= 4. Each block encodes two independent binary digits per player."""
    value = F(1, 3)
    # Difference 0 continues, 1 and 2 pay zero, 3 pays one.
    payoff = (value, ZERO, ZERO, ONE)
    for own in range(4):
        for sign in (-1, 1):
            differences = [sign * (own - other) % 4 for other in range(4)]
            check(sum(payoff[d] for d in differences) / 4 == value,
                  "every pure opposing word")
            check(F(differences.count(0), 4) == F(1, 4), "continuation")
    # A second family for lag >= 2. Current match minus one half is a
    # martingale difference against every opposing bit under a fair bit.
    for opposing in BITS:
        centered = [F(int(own == opposing)) - HALF for own in BITS]
        check(sum(centered) == ZERO, "match innovation")
        check(sum(x*x for x in centered) == HALF, "variance")
    print("PASS  Rolling games. Recursive value =", value,
          "and frequency-test value =", HALF)


if __name__ == "__main__":
    mixture_certificate()
    delayed_transfer()
    likelihood_check()
    rolling_example()
