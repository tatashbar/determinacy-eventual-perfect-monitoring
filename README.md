# Infinite Games with Eventual Perfect Monitoring Have a Value for Every Bounded Borel Payoff: Two Independent Proofs and Results for Several Players

Tohid Atashbar. Version 1.2, 25 December 2026. Not yet peer reviewed.

DOI (all versions): [10.5281/zenodo.25620804](https://doi.org/10.5281/zenodo.25620804). Version 1.2: [ZENODO_NEWVERSION_DOI_HERE](https://doi.org/ZENODO_NEWVERSION_DOI_HERE).

We study infinite games with finite action sets and perfect recall in which the players observe earlier moves only in part, through deterministic partitions, but each player's information eventually distinguishes any two different plays (eventual perfect monitoring). Shmaya (2011) proved that such a two-player zero-sum game has a value when the payoff is the indicator of a Borel set, and asked (Section 6, second question) whether the same holds for general payoffs. We prove that it does, for every bounded Borel payoff, and give two independent proofs. The first proves a stronger statement for finitely many players: continuous maps from the opponents' behavioral strategies to a player's own strategies secure, up to any error, the infimum of the best-response payoff over all opponents' strategies with the same initial part. The second uses blocks of moves, signed scores, finite-dimensional separation and a martingale-transform estimate. For several players we prove inner and outer regularity of minmax probabilities of Borel events, which extends a theorem of Ashkenazi-Golan, Flesch, Predtetchinski and Solan (2025) from perfect monitoring. We also prove that approximate Nash equilibria exist when all payoffs but one are continuous, when two payoffs have a continuous sum and the others are continuous, for Borel tail payoffs when actions are released separately on a predetermined schedule, and under a condition on continuation probabilities for bounded action sets; and we reduce the general existence question to binary actions and payoffs with finitely many values. In general the answer to this question is negative, already for two players: a separate paper (Atashbar 2026b) gives a game with two actions and a fixed observation delay that has no approximate equilibrium. That paper is "Nonexistence of Approximate Nash Equilibria in Two-Player Infinite Games with Eventual Perfect Monitoring", https://github.com/tatashbar/nonexistence-equilibria-eventual-perfect-monitoring, [doi:10.5281/zenodo.25633624](https://doi.org/10.5281/zenodo.25633624).

## Contents

- `paper/`: the text (`determinacy_eventual_perfect_monitoring.pdf`) and its source.
- `replication/`: five small programs with exact finite checks, and their saved output. See its README.
- `SHA256SUMS`: checksums of all files.

To rebuild the PDF, run `pdflatex` three times on `paper/determinacy_eventual_perfect_monitoring.tex`.

## Results and their status

All numbered statements are proved in the text. They use the determinacy of Borel games with perfect information (Martin), which is quoted.

1. Every infinite two-player zero-sum game with finite actions, perfect recall, deterministic eventual perfect monitoring and a bounded Borel payoff has a value (Theorem 1, first proof; Theorem 5, second proof; the case of a fixed observation delay and three payoff values is Corollary 11).
2. For finitely many players, continuous maps into full-support behavioral strategies secure the infimum of the best-response payoff over opponents' strategies with a given initial part, up to any given error, and one independent profile satisfies all these guarantees at once (Theorem 2). This is not a statement about Nash equilibrium.
3. Approximate Nash equilibria exist in special classes of games with several players: continuous best-response values (Corollary 12); all payoffs but one continuous, or two payoffs with a continuous sum and the others continuous (Corollary 13); bounded Borel tail payoffs with separate releases of the actions on a predetermined schedule (Theorem 16), and payoffs that depend on an initial record and the tail (Corollary 17); and games that satisfy a condition on continuation probabilities, with a bound on the number of action profiles that holds for action sets bounded uniformly over dates (Proposition 18). For perfect monitoring the result on tail payoffs and the outline of its proof are due to Ashkenazi-Golan, Flesch, Predtetchinski and Solan (2022, 2025).
4. Minmax probabilities of Borel events against independent opponents are inner and outer regular (Theorem 14), with a consequence for intersections of events (Corollary 15). This carries Theorems 3.1 and 4.1 of Ashkenazi-Golan, Flesch, Predtetchinski and Solan (2025) over from perfect monitoring to eventual perfect monitoring, for finite action sets.
5. The general existence question for approximate equilibria is equivalent to its restriction to binary actions and payoffs with finitely many values (Proposition 19). This is a reduction; the answer to the question is negative (see Limits).

## Limits

Approximate Nash equilibria need not exist for arbitrary bounded Borel payoffs under eventual perfect monitoring. Version 1.0 left this question open; it is answered in the negative in a separate paper, "Nonexistence of Approximate Nash Equilibria in Two-Player Infinite Games with Eventual Perfect Monitoring", https://github.com/tatashbar/nonexistence-equilibria-eventual-perfect-monitoring, [doi:10.5281/zenodo.25633624](https://doi.org/10.5281/zenodo.25633624). In the game given there two players choose simultaneously from two actions, each action is seen by the opponent after a fixed delay of at least two dates, and there is no 10^-4-equilibrium when payoffs are scaled to [0,1]. A second game there has three players and lower-semicontinuous payoffs. The existence results listed above hold under their stated hypotheses and are not affected. For perfect monitoring, Yin (2026, arXiv:2612.40161, a preprint) states a general existence result, which we have not checked. The theorems do not cover eventual monitoring of the outcome alone, general stochastic eventual perfect monitoring, or unbounded payoffs. The programs check finite examples in exact arithmetic and prove nothing about the infinite games. No proof has been formally verified.

## How this work was carried out

The modeling work in this text was carried out by the author with the use of three AI systems, Astra 6.3 (OpenAI), and Claude Fable 5.2 and Claude Opus 5.6 (Anthropic), along with his own AI modeling tool, Economic Modeling Studio ("The Studio"), https://github.com/tatashbar/Economic-Modeling-Studio, under the author's direction and step-by-step guidance. The author chose the problem, directed the work at each stage, decided which results to pursue and set the standards of verification. Under that direction the results, their proofs, the programs and the first version of the text were obtained with Astra. Separate checks were then made with Claude Fable 5.2 and Claude Opus 5.6. The mathematical text was read completely in six parts, each by one reader, as a referee would read it. No statement of the main theorem or of the two proofs was found to be false. One proposition, the sufficient condition on continuation probabilities (Proposition 18), was false as first written for action sets that grow with the date; it is stated here with the bound that repairs it. The readings also led to exact definitions of monitoring, recall and delay, to arguments written out in full (the value identity in the proof of Lemma 4 and the choice of the answers in Section 9), and to the exact scope of the second proof. The passages on uniform revelation, the projection, the equality of the laws and the telescoping were then rewritten for several players and read once more. The programs were read and run again and reproduced the stored output. They check finite cases only. There is no formal proof verification. Version 1.1 changes no statement and no proof. It records the answer of Atashbar (2026b) to the equilibrium question, and it adds to the account of earlier work the example of Shmaya (2011) for eventual monitoring of the outcome and the questions listed by Solan (2025), whose Chapters 7 and 8 were read for this. Version 1.2 again changes no statement and no proof: after a reader pointed out that the credit for the example behind that game of Shmaya (2011) was wrong, it is corrected to Rosenberg and Vieille (2000), and Atashbar (2026a) is cited for the stochastic case. The author has read the statements of the results and followed the overall structure of the proofs, but has not checked every argument line by line. The author is responsible for the content and for any errors. The results have not yet been peer reviewed.

See the section of that name in the text.

The views expressed in this text are those of the author and do not necessarily represent the views of the IMF, its Executive Board, or IMF management.

## Licence

Text and saved output: CC BY 4.0. Programs: MIT. See `LICENSE`.

## Changes in version 1.1

Only passages on the literature changed; no statement and no proof changed.

- The answer to the equilibrium question is recorded: approximate Nash equilibria need not exist under eventual perfect monitoring, by the separate paper named under Limits.
- Shmaya's example of a game without a value under eventual monitoring of the outcome, and the questions listed in Solan's book, are described.
- Two references were added: the separate paper, and Rosenberg, Solan and Vieille (2003).

## Changes in version 1.2

Only passages on the literature changed; no statement and no proof changed.

- The credit for the example behind Shmaya's game (end of his Section 6) is corrected: the example is credited to Rosenberg and Vieille (2000), doi:10.1287/moor.25.1.23.15206, no longer to Rosenberg, Solan and Vieille (2003), which leaves the reference list. The article of 2000 was seen in its abstract only; the text says on what the credit rests, and Sorin (2003) is added for this.
- A separate paper is cited (Atashbar 2026a): "Infinite Games with Stochastic Eventual Perfect Monitoring Need Not Have a Value for Bounded Borel Payoffs", https://github.com/tatashbar/nondeterminacy-stochastic-eventual-perfect-monitoring, [doi:10.5281/zenodo.25638592](https://doi.org/10.5281/zenodo.25638592). It gives a negative answer to the question of Arieli and Levy on bounded Borel payoffs under stochastic monitoring. The paper named under Limits is now Atashbar (2026b).

## How to cite

Atashbar, T. (2026). *Infinite Games with Eventual Perfect Monitoring Have a Value for Every Bounded Borel Payoff: Two Independent Proofs and Results for Several Players.* Version 1.2, 25 December 2026. https://doi.org/10.5281/zenodo.25620804 (all versions); https://github.com/tatashbar/determinacy-eventual-perfect-monitoring. See `CITATION.cff`.
