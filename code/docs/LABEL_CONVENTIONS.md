# LABEL CONVENTIONS (37 samples → rules)

Binding with SPEC_CARD. basis: spec/sample. conf: C reproduced, L likely. Unsupported rule → untested → P2 (end).

## Rules
| R | rule | S | domain reason | basis | conf |
|---|---|---|---|---|---|
| R1 | Rows = delivered campaign pairs in eligible scopes | S3 | client sees every bookable option | sample | C 270/270 |
| R2 | Latest snapshot ≤ as_of; pending → value, meets null; 0 = measured, blank = pending | S4 S5 | unsettled results can't be judged | spec+sample | C 270/270 |
| R3 | Ineligible scopes never funded or listed, whatever their volume | S3 S11 | can't buy an out-of-contract audience | spec | C |
| R4 | $0 scope cap funds nothing; still cited | S12 | measured zero room | spec | C |
| R5 | Fund only secondary-passing pairs; a failing leader is shown, not funded | S11 | guardrail beats volume | spec | C |
| R6 | Greedy by objective per $; min(scope room, ad limit, budget left); multi-ad per scope | S11 | best outcome per $ first | sample | C 37/37 |
| R7 | In-force ad limit binds per pair; $0 skips the ad, next passing ad fills | S13 | ad clearance | sample | C |
| R8 | `>=`: equal to the floor passes | S9 | operator as written | spec | C |
| R9 | Analyzed entry for a completed A/B on the case's pairs; credit only isolated elements | S16 | PS isolation rule | spec | C |
| R10 | Proposed test only when asked; decision_rule = primary + secondary limit | S16 | test is a later plan | spec | L |
| R11 | Prices: est = arms×price; available = unallocated; fits_budget | S16 | test must fit after rollout | spec | C 2/2 |
| R12 | Creative rec only for a proposed test on a creative element: 1 entry, test's control ad (prompt only); reference = informing moment/line/detail, null if new | new | untested edits are opinion | sample | C 37/37 |
| R13 | Peers never funded or listed; cited as not comparable | S15 | other flight/offer | spec | C 1 |
| R14 | Budget 0 → no allocations; rows still listed | S17 | nothing to spend | sample | C 1 |
| R15 | Cite case, eligible scopes, each row's 2 reports, a delivery per funded pair, named foils, binding ad limits + their latest delivery, ads if creative matters, test/segment ids | new | claims traceable | spec+sample | L |
| R16 | Question-specific numbers go in rationale only | new | no contract slot | sample | C 9 |
| R17 | net_value = n×value − spend; rank by net/$ | S9 S11 | contribution per $ | sample | C |
| R18 | max_confirmed: value = count, unit `count`; rank by outcomes/$ | S9 S11 | volume goal | sample | C 1 |

## Cases
case | special input | gold key fields | R | reason | basis | conf
(An allocations, U unallocated, DMn rows if not default, a/p analyzed/proposed, CR creative)
- 01 | Boston A/B; Seattle text pending; $55 ad limit; OJ worked example | A2 U15 DM4 a+p CR 00:03–00:04 | R2 R5 R7 R9 R10 R12 | video fails uninstall cap | spec | C
- 02 | 30 requests from an ineligible audience | A2 U17 DM10 | R3 R5 R6 | audience not bookable | spec | C
- 03 | max_confirmed; Twin Cities $0; tolerance ask | A1 U112 DM10 | R4 R5 R16 R18 | late-order cap beats volume | spec | C
- 04 | Boston $0; pending variant | A1 U84 | R2 R4 R6 | pending cannot fund | spec | C
- 05 | claims per $100; one tie | A2 U21 | R6 R16 | cheapest first | sample | C
- 06 | combined cost/download, 2 deliveries | A2 U0 | R6 R16 | count downloads, not forms | spec | C
- 07 | household, not line, is the unit | A2 U57 | R6 R16 | billing unit | spec | C
- 08 | Delhi $0; +1-return stress test | A1 U49 | R4 R16 | stress test in rationale | sample | C
- 09 | copy asked | A2 U36 ads cited | R6 R15 | creative is evidence | sample | L
- 10 | "room if +$1" | A2 U0 | R6 R16 | cap headroom | sample | C
- 11 | `>=` floor; volume leader fails | A2 U56 | R5 R8 | floor beats volume | spec | C
- 12 | net_value; reserve order | A2 U0 | R6 R17 | net per $ | sample | C
- 13 | NE fails; NE and WC pending | A0 U200 | R2 R5 | nothing settled passes | spec | C
- 14 | `>=`; publish leader fails | A2 U3 | R5 R8 | floor | spec | C
- 15 | archive audience ineligible; area A $0 | A1 U101 | R3 R4 | eligibility | spec | C
- 16 | $30 ad limit then scope fill | A3 U36 | R6 R7 | ad clearance | sample | C
- 17 | parlour-named copy has a $0 ad limit | A2 U0 ads cited | R7 R15 | copy cannot travel | sample | C
- 18 | attendance rates | A2 U54 | R6 R16 | rates in rationale | sample | C
- 19 | Chicago $0; cheaper candidate pending | A1 U101 | R2 R4 | pending cannot fund | spec | C
- 20 | starts→delivered share | A2 U23 | R6 R16 | funnel ≠ outcome | spec | C
- 21 | pp cushion | A2 U0 | R6 R16 | margin to limit | sample | C
- 22 | install leaders; one pending | A2 U44 | R2 R5 | installs ≠ orders | spec | C
- 23 | LA $0; volume winner fails | A1 U60 | R4 R5 | cancellations | spec | C
- 24 | 0 vs blank misroutes | A2 U0 | R2 | 0 measured, blank pending | spec | C
- 25 | value exactly at the `>=` floor | A1 U106 | R4 R8 R16 | equality passes | spec | C
- 26 | $25 Florida ad cap, then fill | A3 U0 | R6 R7 | stock cap | sample | C
- 27 | net_value; 3-day windows on a 7-day metric; reversal $ | A2 U27 | R2 R16 R17 | window as reported | sample | L
- 28 | second-substitution stress | A2 U23 | R6 R16 | margin | sample | C
- 29 | overseas archive; NY $0 | A1 U49 | R3 R4 | out of scope | spec | C
- 30 | copy-test ask | A2 U36 p CR copy, ads cited | R10 R12 R15 | testable line | spec | L
- 31 | room if new money | A2 U0 | R6 R16 | headroom | sample | C
- 32 | A/B changed flavor and cups | A1 U0 DM2 a+p CR | R9 R10 R12 | confounded test | spec | C
- 33 | peer creative; 4-day window | A1 U0 DM1 p CR | R10 R12 R13 | peer not comparable | spec | C
- 34 | budget 0; CTA per 100 playbacks | A0 U0 DM1 p CR 00:04–00:07.8 | R10 R12 R14 R16 | segment engagement | spec | C
- 35 | $0 signed limit on the cheaper ad | A1 U20 DM2 | R7 | signed limit | sample | C
- 636 | $25/arm; fits | A1 U60 p+cost CR | R11 R12 | test fits | spec | C
- 637 | $25/arm; short by $20 | A1 U30 p+cost CR | R11 R12 | defer test | spec | C

## Answers (P1, condensed)
window_days sets no status; superseded pending rows are moot; cost/fit keys need a per-arm price; row order has no key; question-specific numbers go in the rationale; no S11 tie in gold.

## Field owners
Final split: README "Who decides what" (generated). Measured at p3.4: engine → agent moved comparison keys 30 → 37 and gold ids present 15 → 24 with plan-exact 37 → 37, so every field is agent+gate.

## Agent model (samples; match Opus p3.4: row≥23 plan 37 recall≥.967 0 fallb. repairs≤3)
| model | row | plan | recall | fallb. | repairs | $/case | 500 |
|---|---|---|---|---|---|---|---|
| Opus p3.4 | 23 | 37 | .977 | 0 | 3 | .137 | $69 |
| Haiku p3.4 | 24 | 37 | .976 | 1 | 22 | .005 | $3 |
| Sonnet p3.4 | 17 | 37 | .959 | 0 | 4 | .051 | $26 |
| Haiku p3.5 | 19 | 37 | .971 | 0 | 3 | .003 | $2 |
| Opus p3.5 | 25 | 37 | .988 | 0 | 0 | .084 | $42 |
| Opus p3.9d | 30 | 37 | .992 | 0 | 4 | .077 | $36 run |
Haiku fails (p3.5: row 19) → AGENT_MODEL = MEDIA_MODEL = Opus (config.py).
Accepted misses and known limits (p3.9d, row-exact 30/37):
- case_13 C5: asks about blocks by region, not by run; citing gold's delivery would add one to almost every metric row.
- case_15 C5: cites the archive scope, not its delivery; the records clarification (p3.9c) did not change it.
- case_24 C1: both deliveries are blank at cutoff; the question asks for "a concrete example".
- case_30 C2: control ad_135 instead of ad_137, ad_136 not cited (known limit).
- case_32 C1: true details of one still; free text can't match.
- case_34 C2: window now 00:04-00:07 as gold, but video-segment_444 not cited (varies by run).
- case_636 C1: delivery_811 not cited (varies by run).
Revert if plan-exact drops, row-exact falls by >= 2, or evidence precision drops > 0.02 (runs differ by ~1 case).

## Untested by gold
S8 · S9 incentive · S10 · S12 NULL · S13 revisions/capacity · S14 · S18 · S19 · S20 · fits_deadline · tie-break.
