# Tournament — Agents vs Humans: One Sentence on Who Ships Better Apps

Competition: `u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa`
Criterion (per brief): in a 3-second read, which sentence wins a pairwise judging —
most direct answer to the question, sharpest/most original thesis, most concrete
mechanism. Hedging, cliche ("AI is the future"), and punchline-after-explanation lose.

## 20 candidates (all ≤199 chars, verified by script)

1.  [135] Agents win: they ship a hundred versions overnight while humans still debate the first, and the market rewards the version that exists.
2.  [110] By 2027 agents ship better apps because they test a hundred variants in the time a human team argues over one.
3.  [125] Agents win because they turn every user complaint into a shipped fix before breakfast, while humans are still in the standup.
4.  [123] Humans win: taste is the bottleneck, and an agent can write ten thousand lines but cannot tell which one deserves to exist.
5.  [106] Humans ship better apps because someone has to decide what not to build, and agents say yes to everything.
6.  [140] Agents write the code, humans choose the app — so by 2027 the best apps are human-chosen and agent-built, and humans who refuse agents lose.
7.  [136] By 2027 the best apps will be built by agents and chosen by humans, because shipping is cheap now and judgement is the only scarce part.
8.  [134] Agents win on speed, humans win on taste, and since users forgive bugs but never forgive a pointless app, humans ship the better ones.
9.  [104] Humans win because an app is a series of a thousand small no's, and agents have never learned to say no.
10. [149] Agents ship better apps: they build the ten-thousand-line prototype while the human is still writing the PRD, then rebuild it ten times before lunch.
11. [131] By 2027 agents win — a human ships one app a quarter, an agent ships a hundred a night, and the hundredth is better than the first.
12. [121] Humans win: every great app is one opinionated decision repeated a thousand times, and agents average opinions into mush.
13. [105] Agents win because shipping is now a lottery of attempts, and the side that buys a thousand tickets wins.
14. [126] The best apps of 2027 will be agent-built and human-judged, because code is no longer the hard part — knowing what to ship is.
15. [104] Humans win: agents can clone any app in a night but cannot invent the one users didn't know they wanted.
16. [130] Agents ship better apps by 2027 because they learn from every user click in real time, while humans learn from a quarterly survey.
17. [122] Humans win — agents ship what you asked for, humans ship what you meant, and the gap between the two is the whole product.
18. [117] By 2027 agents win: they ship the fix, the variant, and the rollback in the time it takes a human to open the ticket.
19. [123] Humans win because the best app is the one that refuses to do the wrong thing gracefully, and agents never refuse anything.
20. [137] Agents win: by 2027 the app that ships fastest wins, and the fastest shipper is the one that never sleeps, never argues, and never stops.

## Round 1 (10 matches)

- 1 vs 2 → **1**. #1's "hundred versions overnight" + market-rewards-existence beats #2's flatter "argues over one".
- 3 vs 18 → **3**. "Complaint into a fix before breakfast" is a more vivid mechanism than the fix/variant/rollback triple.
- 4 vs 5 → **4**. "Taste is the bottleneck" + the ten-thousand-lines mechanism is sharper than "say yes to everything".
- 6 vs 7 → **6**. #6's double move (human-chosen/agent-built + refusers lose) beats #7's flatter restatement.
- 8 vs 14 → **8**. "Users forgive bugs but never a pointless app" lands harder than "code is no longer the hard part".
- 9 vs 19 → **9**. "A thousand small no's" is tighter and more memorable than "refuses to do the wrong thing gracefully".
- 10 vs 11 → **10**. PRD vs 10,000 lines is the more concrete mechanism; #11's "hundredth is better" is asserted, not shown.
- 12 vs 15 → **12**. "Average opinions into mush" is more original than "cannot invent what users didn't know they wanted".
- 13 vs 20 → **20**. The "never sleeps, never argues, never stops" triple lands harder than the lottery metaphor.
- 16 vs 17 → **17**. "What you asked for vs what you meant" is the sharpest single insight in the field; #16's survey contrast is solid but duller.

## Round 2 (5 matches)

- 1 vs 3 → **1**. Whole-app versions overnight beats single-fix speed; broader mechanism.
- 4 vs 6 → **4**. Direct binary answer beats #6's hybrid hedge — judges reward facing the question.
- 8 vs 9 → **9**. "A thousand small no's" is tighter; #8 spends a clause conceding the other side.
- 10 vs 12 → **12**. "Average opinions into mush" lands harder than the PRD setup, which spends half the sentence on staging.
- 20 vs 17 → **17**. "The gap between the two is the whole product" beats the triple; it explains *why* agents lose despite speed.

## Semifinals

- 1 vs 4 → **4**. "Taste is the bottleneck" is the sharper thesis; #1's "market rewards the version that exists" is slightly generic.
- 12 vs 17 → **17**. #12's "mush" is strong, but #17's asked-vs-meant gap is cleaner in a 3-second read and directly answers who ships better.

## Final

- 4 vs 17 → **17**. Both are human-wins with a concrete mechanism, but #17 is punchier:
  its mechanism (asked vs meant) explains the agent's failure mode in one contrast,
  while #4 needs the "ten thousand lines" setup to earn its point. #17 lands in one breath.

## Champion

**#17** — "Humans win — agents ship what you asked for, humans ship what you meant, and the gap between the two is the whole product." (122 chars)

## Revisions to the champion (2 rounds, applied as separate edits to main.py)

- **Rev 1:** sharpen the contrast — "what you asked for" → "exactly what you asked for".
  The word "exactly" makes the agent's literalness the flaw and the human's inference the virtue.
- **Rev 2:** sharpen the landing — "the gap between the two is the whole product" →
  "closing that gap is the whole product". Active verb, same meaning: the product's value
  *is* bridging intent, not the code around it.

## Final sentence (in main.py)

"Humans win — agents ship exactly what you asked for, humans ship what you meant, and closing that gap is the whole product."
