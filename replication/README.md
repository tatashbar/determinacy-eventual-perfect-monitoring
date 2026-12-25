# Exact finite checks

Five small programs in Python 3. They use only the standard library, exact fractions, and no random numbers. Run them from the repository root:

```
python3 -I replication/run_all.py
```

`run_all.py` runs the five programs, prints their output and compares it with the saved output `expected_output.txt`. Each program can also be run alone.

| Program | What it checks | Place in the text |
| --- | --- | --- |
| `declaration_game_law.py` | In an alternating binary game with nine moves and an observation delay, for one fixed pair of strategies: the law of play computed directly equals the law computed through the declaration game, once with each player as the one who responds. Two further lines are plain arithmetic: the distance between two laws written down by hand, and the bound 1/4 + e/2 of the example on upper semicontinuous minorants. | Lemma 4, equation (1); Section 15 |
| `continuous_rounding.py` | In a game with four moves and 169 strategies of the opponent: the rounding weights, the coupling bound, full support, the behavioral strategy obtained from the mixed plan by ratios, and the loss from the uniform mixture. The fixed point and the continuity of the maps are not tested. | Theorem 2, Section 5 |
| `block_score_identities.py` | (1) One numerical certificate with signed scores and two polar pieces; it illustrates the separation step and is not a step of the proof. (2) The retained-mass identity in an example with two labels. (3) Components of the estimate for martingale transforms on one tree with 256 paths, not its final bounds. (4) The one-block identities behind the values 1/3 and 1/2 of the two examples with a fixed lag. | Lemma 10; equation (9); Lemma 7; Section 13 |
| `equilibrium_examples.py` | Arithmetic on small tables for two examples: prefix benchmarks equal to zero with a gain of 1/2, and a release date that depends on the initial moves. The release times and the infinite play are assumed, not computed. | Sections 14 and 16 |
| `binary_encoding.py` | One game with one stage, three players and 64 word profiles: the gain from correcting an invalid word, the comparison of valid deviations and the loss from the correction. The two bounds checked at the end, on the probability of an invalid word and on the regret, exceed one in this example and hold trivially, so they illustrate the encoding and test nothing. | Proposition 19 |

All checks are small finite examples in exact fractions. They prove nothing about the infinite game, and no statement of the text rests on them.
