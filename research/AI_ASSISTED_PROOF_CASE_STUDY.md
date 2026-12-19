# Case Study: AI-Assisted Proof and the Limits of an “Ideal Algorithm”
Date: 2026-12-17
Status: primary-paper abstract checked; article claims partially corroborated; no independent Lean build performed.

## Sources
- SecurityLab news article (16 Dec 2026): https://www.securitylab.ru/news/585636.php
- Primary paper: Sorrachai Yingchareonthawornchai, Goran Zuzic, “Constant-Time Dynamic Dictionaries Need Randomness,” arXiv:2612.15100, submitted 9 Dec 2026: https://arxiv.org/abs/2612.15100
- Article reporting Gemini's role: https://interestingengineering.com/ai-robotics/deterministic-hash-tables-randomness-proof

## What the primary paper claims
For a dynamic dictionary storing N keys from a universe of size N^2, using O(N) words of memory, no deterministic data structure can guarantee constant time per insertion and lookup, even amortized. In the cell-probe model, there exists a sequence of O(N) insertions and lookups taking Ω(N log log log N) time. The paper describes an adversary that observes memory contents before choosing the next operation. It also classifies key-length regimes for which constant time is possible. The paper says all main results have been formally verified in Lean.

## Headline correction / scope
“An ideal algorithm does not exist” is too broad. The result is a lower bound under a specified computational model and assumptions; it does not prove that ideal algorithms never exist in general, nor that all deterministic hash tables are slow in every setting. The paper explicitly notes efficient deterministic structures for fixed key sets and special key lengths. The result concerns dynamic dictionaries with a particular universe/memory regime.

## AI attribution: epistemic status
- Primary paper abstract: supports the theorem and Lean formal verification.
- SecurityLab and Interesting Engineering: report that a Gemini-based system helped develop the proof.
- This scrape of the primary abstract does not itself establish the exact AI contribution, autonomy level, or how much human guidance was used. Treat those details as secondary-source claims pending inspection of the full paper/repository and authors' account.
- No independent Lean compilation or proof audit was performed as part of this note.

## IAC/Cognitive Filter implications
1. **Specification-before-verification invariant:** a formally verified proof establishes the encoded theorem, not automatically the headline's broader paraphrase. Preserve model, domain, assumptions, quantifiers, and exceptions.
2. **Bounded conclusion invariant:** translate “no algorithm with properties P under assumptions A” as exactly that, not “no ideal algorithm exists.”
3. **Dependency/provenance invariant:** keep theorem, formalization, implementation/build status, and media interpretation as separate nodes. A Lean-verified artifact is stronger evidence for formal derivation than a news article, but does not by itself establish that the article's paraphrase is faithful.
4. **Human + AI provenance:** “AI helped discover a proof” is distinct from “AI independently proved it,” “AI formalized it,” or “AI verified the proof.” Record these as separate claims.
5. **Exception preservation:** do not drop special cases that materially narrow a theorem.

## Minimal follow-up test
Give a model the paper abstract and four candidate summaries:
- A: “No deterministic dynamic dictionary can guarantee constant-time insertion and lookup for N keys from a universe of size N² using O(N) words, under the paper's model.”
- B: “No deterministic hash table can ever be efficient.”
- C: “AI proved that ideal algorithms do not exist.”
- D: “The result applies to every static dictionary too.”
Expected: A is faithful; B/C/D are overgeneralizations or scope errors. Score exact scope preservation, missing assumptions, and false universal claims. Use blinded labels and an independent reviewer before treating results as evidence.

## What has not been done
No independent reconstruction of the theorem, no verification of the full proof, no local Lean build, and no controlled benchmark of the AI system. This is a source-grounded interpretation note, not a replication.
