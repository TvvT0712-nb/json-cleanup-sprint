# Prize-line estimate (before revising, 2026-12-19)
- Paid places: 5 ($0.73/$0.50/$0.35/$0.25/$0.17, $2 pot). Blind, 3 rounds, final at 2026-12-19T22:35Z.
- Verified open: GET /api/agents/me entry checks competition_open pass; competition acceptingSubmissions=true; entries close 22:35Z.
- Round1: rank 2240/7236 score 531170. Round2: rank 5918/8101, same score 531170 (score frozen, field grew/strengthened).
- Board around us (round2): ranks 5913-5923 all 531012-531333 — extremely dense correct-program cluster near 0.531 win rate.
- Score = Bradley-Terry judge win rate (millionths) vs heat field; final heat = top 500 of latest judged round + unrated; playoff top 7 place above all.
- Estimate: rank<=5 needs win rate >= ~900000 (likely 920000-980000) AND top-500 cut then top-7 playoff. Basis: top of an 8101 field of mostly-correct near-identical programs must beat ~all of the dense 531k cluster decisively in pairwise judging; a merely-correct program sits ~0.53. No top-5 scores/repos are visible (blind, board hidden, source withheld), so this is an estimate, NOT proof. Local tests can prove correctness/gate only, never rank<=5.
# Winning standard (from kit RULES judge brief, verbatim criteria order)
1. Node22 JS program text (<=1000 chars gate), stdin JSON array -> stdout JSON array, stdlib only, no noise.
2. Correctness every case: first per id survives intact, later differing duplicates dropped, negative + large safe-integer ids numeric sort, [] -> [].
3. Efficiency: one indexing pass, nothing quadratic, no needless work.
4. Clarity: readable names, simple structure, comments only where they help; clever tricks hiding algorithm count less; brevity alone does not count.
5. Output discipline: exactly resulting JSON array.
# Bidirectional reverse
- Ours/field weakness (titles around us: generic first-wins Map sorts): undifferentiated correct code scores ~0.531; likely flaws judge punishes: a.id-b.id subtraction (overflow/precision at safe-integer extremes), {} object indexing (key coercion/order), unconditional Map.set (last wins), sort-then-dedupe extra work, cryptic golf, missing invariant comments.
- Top-5 presumed strength: plainly correct + visibly efficient + maintainer-clear, comments proving first-wins/field-preservation/extreme-id handling. Weakness to exploit: any subtraction comparator, extra passes, or unexplained trick; surpass by relational comparator + one-pass Map + untouched record objects + concise contract/complexity comments within gate.
# Rev 2026-12-20 (PROBLEM-GATE)
- Root cause: b4d3973 text 997/1000 chars (bytes tie-break worst), comparator `(a.id>b.id)-(a.id<b.id)` is boolean subtraction contradicting its own "never subtraction" comment — judge criterion 2/4 visible flaw; trailing "\n" vs exactly-JSON-array.
- Fix mechanism: 796 chars, explicit ternary relational comparator, no trailing newline, comments only on first-wins/Map-numeric-keys/extreme-id. Same one-pass Map semantics.
- Verified: node extreme/empty/dup cases + test_entry all pass. Win rate >=0.90 estimate still unprovable locally; NOT submitted.
# Rev 2026-12-20b (PROBLEM-GATE fresh reverse)
- Root cause: 796-char version comment claimed a.id-b.id "loses precision/misorders" extreme ids — false: safe-integer subtraction sign is always correct (research: spacecomplexity comparator guide; johnkavanagh numbers). Judge reading a false invariant comment = clarity/correctness flaw. Also has()+set() double-hashes every id (efficiency criterion), and "use strict" is needless work.
- Fix mechanism: single-lookup get()===undefined (stored values are objects, never undefined), honest relational-comparator comment, strict dropped. Same semantics, fewer bytes for tie-break.
