# Evaluation · scored-v4-p3.9d-j1

- run id: `scored-v4-p3.9d-j1`
- PROMPT_VERSION: p3.9d
- model: claude-opus-5-5
- output: `output.csv` sha256 `6d36878676e828b53a3352744b2fd1693bca727362993483106630111b5f3796`
- traces: `code/traces`
- cases: 500; PASS 410, FLAG 86, FAIL 4

## Known limitations (generated from this run)

- Untested by gold: S18 creative fit released $6,264 over 46 fit=true pairs; S12 NULL caps funded $2,950 over 21 pairs. Both carry per-case flags and have known-answer custom cases (evaluation/custom_cases/, s12_null_cap/).
- R2 on 4 case(s) (case_52, case_219, case_541, case_596): a completed test pooled an ineligible-audience delivery; the agent reports eligible-only rates, this evaluator expects the pooled ones. The spec pools "when the evidence supports pooling them", so this is an open interpretation, not a fixed bug.
- Run-to-run variation: temperature cannot be set on the agent model; single sample runs differ by about one case. Plans and metric rows are engine-owned and deterministic; citations and wording vary.
- The rationale number check is weak for whole numbers: a random integer 0-300 passes 20% of the time on this output (seeded, first 50 rows).

## Summary

| verdict | cases |
|---|---|
| PASS | 410 |
| FLAG | 86 |
| FAIL | 4 |

| top failure reasons (check) | cases |
|---|---|
| R2 | 4 |

| flag type | count |
|---|---|
| S18 | 130 |
| S12 | 21 |
| engine fallback | 1 |

E4 (data heuristic, summary only): 307 cases with a possible singled-out record not cited.

## Judge (independent model)

- model claude-haiku-5-5, version j1; judged 500, skipped 0, errors 0
- supports_plan: yes 148, partly 341, no 11
- contradictions: 184; cases with facts_not_in_row: 346
- records the question points at: 840 verified, 335 dropped (quote or id not verifiable); E5 judge notes (pointed-at record missing from the records ask): 608
- judge findings are summary counts, never per-case FLAGs.

## Cases (request order)

### case_36 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['ad_09 signed contribution $22 per unit and ad_11 $25 per uni', 'rationale claims ad_09 net value $4819.36 is 280 x $22 and a', 'rationale states ad_11 is not funded because only one $125 b']
- judge (summary only): E5 judge: question points at scope_1379 ("Target") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_4980 ("Count individual featured Apple units that were paid for and fulfilled") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_limits, get_limits; 3: draft_plan; 4: submit_plan

### case_37 · PASS
- reason: all checks pass
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_reports, get_limits; 3: draft_plan; 4: submit_plan

### case_38 · FLAG
- reason: S12 ad_67@scope_329 $145 in a NULL-cap scope with no ad limit (untested by gold)
- flag: S12 ad_67@scope_329 $145 in a NULL-cap scope with no ad limit (untested by gold)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_41 · PASS
- reason: all checks pass
- trace steps: 1: get_case, get_candidates; 2: get_comparisons, get_reports, get_reports, inspect_creative, inspect_creative; 3: draft_plan; 4: submit_plan

### case_43 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['20 final outcomes']
- judge (summary only): E5 judge: question points at outcome-report_1643 ("retained Fold8 switcher orders") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad-limit_71 ("the last $160 today") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_limits, get_limits; 3: draft_plan; 4: submit_plan

### case_44 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ["Barnes & Noble client name and the 'one more $125 block' fra", 'ad_50 contribution $22 vs ad_51 $25 per retained unit is app']
- judge (summary only): E5 judge: question points at scope_1380 ("Which product should lead?") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_4984 ("Count paid, fulfilled orders for eligible playsets that customers keep through t") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_4986 ("Count paid, fulfilled orders for eligible playsets that customers keep through t") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_limits, get_limits; 3: draft_plan; 4: submit_plan

### case_46 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "delivery_1963 counts only outbound clicks in an ineligible scope, so it is not a usable benchmark."
- judge (summary only): judge facts_not_in_row: ['ad_61 ($5.64) gets nothing because the budget is used up']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_peer_benchmarks, get_reports, get_reports; 3: get_limits, draft_plan; 4: submit_plan

### case_47 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "All $135 goes to ad_162 in US Eastern at $4.36 per cross-post with a 10.75% failure rate, under the 12% limit."
- judge (summary only): judge facts_not_in_row: ['ad_58 costs $5.08 more per outcome', 'ad_58 gets nothing because the budget is used up', 'US Pacific is ineligible']
- judge (summary only): E5 judge: question points at scope_177 ("where could we repeat it?") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at scope_178 ("where could we repeat it?") but the records ask omits it (not cited)
- trace steps: 1: get_case, get_candidates; 2: get_comparisons, get_reports, inspect_creative, inspect_creative; 3: draft_plan; 4: submit_plan

### case_48 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['ad_54 control 44 attended qualified demos, 33/176 no-show, a']
- judge (summary only): E5 judge: question points at ad_160 ("What can we claim and where could we repeat it?") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at delivery_594 ("Count one attended Token Spend Management demo per qualifying company.") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_comparisons, get_reports, get_reports, inspect_creative, inspect_creative; 3: get_reports, get_limits; 4: draft_plan; 5: submit_plan

### case_49 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['(iOS)', 'web scopes are ineligible']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_50 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "ad_05 NYC rejected: 14.29% rejection fails 12%."
- judge (summary only): judge facts_not_in_row: ['ad_01 NYC $47 (signed limit)', 'The $50 two-arm test fits the $51 left', 'reports January 31']
- judge (summary only): E5 judge: question points at scope_287 ("New York City") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad-limit_10 ("Use the signed New York placement quote to price the test") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_1499 ("Count each eligible anchoring-kit request once after fulfillment confirms it") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, get_limits, get_reports, get_reports, get_reports, get_comparisons; 3: inspect_creative, inspect_creative; 4: draft_plan; 5: submit_plan

### case_52 · FAIL
- reason: R2 ab-test_52: finding does not state pooled number(s) ['arm_02 8.41']
- failed: R2 ab-test_52: finding does not state pooled number(s) ['arm_02 8.41']
- flag: S18 ad_71@scope_191 fit=False: requirement "For the next Nashik placement, the only cleared render of the common storefront photo is t" [ad-limit_703]; observation ""
- flag: S18 ad_167@scope_191 fit=False: requirement "For the next Nashik placement, the only cleared render of the common storefront photo is t" [ad-limit_704]; observation ""
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "All $150 is held back."
- judge (summary only): judge facts_not_in_row: ["the cleared top-76% render can't be checked", 'Both ads use the storefront image that shows a Sambhajinagar', 'the new opening line costs $8.80 per purchase vs $7.34 for t', 'so it gets no credit']
- judge (summary only): E5 judge: question points at outcome-report_1302 ("Reconcile the assignment audit, paid receipts and rejected codes") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at secondary-report_716 ("Reconcile the assignment audit, paid receipts and rejected codes") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_1298 ("Count one paid receipt-verified purchase per eligible campaign code.") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, inspect_creative, inspect_creative, get_comparisons, get_reports, get_reports; 3: get_reports; 4: draft_plan; 5: submit_plan

### case_54 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "so ad_41's booking supports more orders; only one indivisible block may be booked, no partials."
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_55 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "ad_46 is not funded: 0 settled downloads, so run its follow-up creative test."
- judge (summary only): judge facts_not_in_row: ['ad_46 settled count of 0 downloads is not reconciled with th', 'follow-up creative test for ad_46 is conditional on settled ']
- judge (summary only): E5 judge: question points at ad_46 ("Recommend a follow-up creative test for ad_46 only if the current cohort has a s") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad_47 ("What can we commit now") but the records ask omits it (not cited)
- judge (summary only): E5 judge: question points at outcome-report_1661 ("Credit the first confirmed delivery of the assigned AI factory guide after an el") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_limits, get_comparisons; 3: inspect_creative, inspect_creative; 4: draft_plan; 5: submit_plan; 6: submit_plan

### case_57 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['delivery_1967 only reports outbound clicks in an ineligible ', 'transfer failures at 6.67%', '$6.30 for ad_29']
- trace steps: 1: get_case, get_candidates; 2: get_peer_benchmarks, get_reports, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_58 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['ad_131 failure rate 8.89% is 28/315 - matches row', 'ad_184 verified publishes settle 2026-09-01 as stated in out', 'rerun the readout once they settle']
- judge (summary only): E5 judge: question points at scope_241 ("Texas") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_1450 ("Count one first sandbox campaign that passes publication verification per eligib") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_reports, get_comparisons, get_limits; 3: get_limits; 4: draft_plan; 5: submit_plan

### case_59 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['net value $359.8 vs $240.8', 'net value $359.8', '$240.8 for ad_102 under signed contribution terms']
- judge (summary only): E5 judge: question points at scope_340 ("CHAGEE has one Los Angeles pickup placement") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, get_reports, get_reports; 3: draft_plan; 4: submit_plan; 5: submit_plan

### case_60 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['ad_72 cheaper at $6.22 per verified purchase rejected for 11', 'ad_71 has 8% invalid-code rate within 10% cap']
- judge (summary only): E5 judge: question points at scope_343 ("Count one eligible paid parlour purchase per campaign code, verified by the stor") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_limits; 3: draft_plan; 4: submit_plan

### case_61 · FLAG
- reason: S18 ad_64@scope_1087 fit=True: requirement "Placement approval requires the shipped creative to use football-season first-app-session " [case_61]; observation "New to the DraftKings fantasy app? Eligible adults can download it and see what "
- flag: S18 ad_64@scope_1087 fit=True: requirement "Placement approval requires the shipped creative to use football-season first-app-session " [case_61]; observation "New to the DraftKings fantasy app? Eligible adults can download it and see what "
- flag: S18 ad_63@scope_1087 fit=False: requirement "Placement approval requires the shipped creative to use football-season first-app-session " [case_61]; observation ""
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "and its copy explains the first session"
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, inspect_creative, inspect_creative, get_comparisons, get_reports; 3: get_reports, draft_plan; 4: submit_plan

### case_62 · PASS
- reason: all checks pass
- judge (summary only): E5 judge: question points at outcome-report_2833 ("first submitted reviews of passing agent changes") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_2835 ("first submitted reviews of passing agent changes") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_63 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=no
- judge (summary only): judge contradiction: "The engine books ad_29's $62 block (64 outcomes per $414.16, best per dollar), leaving $83 unallocated"
- judge (summary only): judge facts_not_in_row: ['best per dollar']
- judge (summary only): E5 judge: question points at scope_345 ("Dallas–Fort Worth") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, get_reports, get_reports; 3: draft_plan; 4: draft_plan; 5: submit_plan

### case_64 · FLAG
- reason: S18 ad_132@scope_1089 fit=True: requirement "Placement approval requires the shipped creative to use views-without-conversions creative" [case_64]; observation "On-screen text (white):** "Cut the bull$pend.""; "3M+ views and no conversions? Smells a lot like bullspend. LinkedIn Ads"
- flag: S18 ad_132@scope_1089 fit=True: requirement "Placement approval requires the shipped creative to use views-without-conversions creative" [case_64]; observation "On-screen text (white):** "Cut the bull$pend.""; "3M+ views and no conversions? Smells a lot like bullspend. LinkedIn Ads"
- flag: S18 ad_131@scope_1089 fit=False: requirement "Placement approval requires the shipped creative to use views-without-conversions creative" [case_64]; observation ""
- judge (summary only): judge facts_not_in_row: ['No completed test isolates step-before-benefit order']
- judge (summary only): E5 judge: question points at scope_1089 ("under the placement review") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, inspect_creative, inspect_creative, get_comparisons, get_reports; 3: draft_plan; 4: draft_plan; 5: submit_plan

### case_65 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['ad_61 costs $1.54 more per outcome']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_67 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['Osaka is ineligible', 'ad_123 cut from 488 placed to 80 by signed review', 'ad_124 net $3745.92 vs ad_123 $2401.92 as retained-eligible ']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_68 · PASS
- reason: all checks pass
- judge (summary only): judge facts_not_in_row: ['once the budget ran out']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_peer_benchmarks, get_reports, get_reports; 3: inspect_creative, inspect_creative; 4: draft_plan; 5: submit_plan

### case_70 · FLAG
- reason: S12 ad_92@scope_351 $125 in a NULL-cap scope with no ad limit (untested by gold)
- flag: S12 ad_92@scope_351 $125 in a NULL-cap scope with no ad limit (untested by gold)
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['19 final outcomes']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_limits, get_limits; 3: draft_plan; 4: submit_plan

### case_71 · FLAG
- reason: S18 ad_200@scope_1094 fit=True: requirement "The training-story slot needs the forward-facing outdoor running footage with the training" [ad-limit_819]; observation "**00:00.0:** A woman with her hair in a bun stands on a suburban street under a "; "White overlay text reads: "Signed up for a 5K with my runner sister... accidenta"; "She wears a mauve-pink sports bra and matching leggings, a black running vest, a"
- flag: S18 ad_200@scope_1094 fit=True: requirement "The training-story slot needs the forward-facing outdoor running footage with the training" [ad-limit_819]; observation "**00:00.0:** A woman with her hair in a bun stands on a suburban street under a "; "White overlay text reads: "Signed up for a 5K with my runner sister... accidenta"; "She wears a mauve-pink sports bra and matching leggings, a black running vest, a"
- flag: S18 ad_201@scope_1094 fit=False: requirement "The training-story slot needs the forward-facing outdoor running footage with the training" [ad-limit_820]; observation ""
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "I'm putting all $150 into ad_200 at $13.45 per order with 6.67% returns, within the 10% limit."
- judge (summary only): judge facts_not_in_row: ['ad_201 cost $3.51 less per order', 'ad_201 clip is a side profile, which the signed placement sp', 'ad_200 at $13.45 per order with 6.67% returns', 'ad_200 is the training-caption, forward-facing running frame']
- judge (summary only): E5 judge: question points at video-segment_560 ("framing of the actual clips") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, inspect_creative, inspect_creative, get_comparisons, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_72 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['ad_86 is left unfunded because the budget is used up', 'Meesho engagement window and definition differ from client w']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_peer_benchmarks, get_reports, get_reports; 3: inspect_creative, inspect_creative; 4: draft_plan; 5: submit_plan

### case_73 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['ad_135 metric figures $4.91 per review and 10% failures', 'ad_136 costs $6.22 per review', 'ad_136 gets no funding once the budget is used']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_peer_benchmarks; 3: draft_plan; 4: submit_plan

### case_74 · FLAG
- reason: S12 ad_127@scope_352 $160 in a NULL-cap scope with no ad limit (untested by gold)
- flag: S12 ad_127@scope_352 $160 in a NULL-cap scope with no ad limit (untested by gold)
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['22 final retained orders', '2 final']
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, get_reports, get_reports; 3: draft_plan; 4: submit_plan; 5: submit_plan

### case_75 · FLAG
- reason: S18 ad_54@scope_1102 fit=True: requirement "This awareness placement is for cost ownership. Artwork must show a team, project or key-l" [ad-limit_638]; observation "Need to know which teams own your AI spend?"; "See spend by team, project or key where available."; "Learn More"
- flag: S18 ad_54@scope_1102 fit=True: requirement "This awareness placement is for cost ownership. Artwork must show a team, project or key-l" [ad-limit_638]; observation "Need to know which teams own your AI spend?"; "See spend by team, project or key where available."; "Learn More"
- flag: S18 ad_55@scope_1102 fit=False: requirement "This awareness placement is for cost ownership. Artwork must show a team, project or key-l" [ad-limit_641]; observation ""
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "Fund ad_54 in Northeast with $130: $12.58 per attended demo, 17.74% no-show, under the 20% limit."
- judge (summary only): judge facts_not_in_row: ['Its team/project/key ownership subhead and Learn More button', "ad_55 Request a demo button and provider/model art don't fit"]
- judge (summary only): E5 judge: question points at ad-limit_638 ("Which paid unit would you put into the reserved placement once you reconcile the") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad-limit_641 ("reconcile the signed placement note with the actual art and button") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad_54 ("Say what visual cue must survive a refresh.") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, inspect_creative, inspect_creative, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_76 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['ad_21 fails the audit at 83.33%', 'The Dublin scope is ineligible']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: get_limits; 4: draft_plan; 5: submit_plan

### case_77 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['ad_158 treatment gain attributed to opening line and CTA cha', '2.07x gain']
- judge (summary only): E5 judge: question points at scope_167 ("where could we repeat it?") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_comparisons, get_reports, get_reports, inspect_creative, inspect_creative; 3: draft_plan; 4: submit_plan

### case_78 · FLAG
- reason: S18 ad_219@scope_1104 fit=True: requirement "The white SKU display is the only approved presentation for this placement. The still must" [ad-limit_927]; observation "The upper is white leather with a smooth finish"; "The upper is white leather with a smooth finish, with navy blue trim around the "; "One Nike Swoosh on the side panel, in a metallic silver/white finish outlined in"
- flag: S18 ad_219@scope_1104 fit=True: requirement "The white SKU display is the only approved presentation for this placement. The still must" [ad-limit_927]; observation "The upper is white leather with a smooth finish"; "The upper is white leather with a smooth finish, with navy blue trim around the "; "One Nike Swoosh on the side panel, in a metallic silver/white finish outlined in"
- flag: S18 ad_218@scope_1104 fit=False: requirement "The white SKU display is the only approved presentation for this placement. The still must" [ad-limit_928]; observation ""
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['Rationale says the white-upper still with navy-outlined Swoo', 'ad-limit_927 and ad-limit_928 state $125 limit in force sinc']
- judge (summary only): E5 judge: question points at scope_1104 ("California has one Air Monarch IV placement under a retailer inventory reservati") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_5270 ("Count one paid and fulfilled eligible Air Monarch IV order once it is retained a") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, inspect_creative, inspect_creative, get_comparisons, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_80 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "All $140 goes to ad_178 in US Eastern at $4.40 per checkout, half ad_107's $8.81, with 0.95% misrouting (limit 2%)."
- judge (summary only): judge facts_not_in_row: ['ad_178 cost $4.40 per checkout', 'ad_107 cost $8.81 per checkout', 'misrouting 0.95% (limit 2%)']
- judge (summary only): E5 judge: question points at outcome-report_1390 ("first completed checkout on the assigned Payment Link in test mode") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at delivery_667 ("the improvement in first completed assigned test-mode checkouts") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at scope_221 ("where could we repeat it") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at scope_222 ("where could we repeat it") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_comparisons, get_reports, get_reports, inspect_creative, inspect_creative; 3: draft_plan; 4: submit_plan

### case_81 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['final reconciled', 'ranks lower']
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_82 · PASS
- reason: all checks pass
- judge (summary only): judge facts_not_in_row: ['no completed test exists']
- judge (summary only): E5 judge: question points at ad-limit_492 ("next week’s budget") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad_135 ("The draft creative question is ‘should the ad show a passing test result before ") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, get_comparisons, get_reports, get_reports; 3: inspect_creative, inspect_creative, draft_plan; 4: submit_plan

### case_83 · PASS
- reason: all checks pass
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_limits, get_reports, get_comparisons; 3: draft_plan; 4: submit_plan

### case_85 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['ad_97 control copy with uninstall rate 9.47% meets limit', 'ad_174 pending until 2026-10-22 after 10-21 deadline']
- judge (summary only): E5 judge: question points at outcome-report_1364 ("Review the A/B report for fulfilled first app orders") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at secondary-report_749 ("Can the team apply the proposed creative edit in Colorado before the next flight") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_comparisons, get_reports, get_reports, inspect_creative, inspect_creative; 3: draft_plan; 4: submit_plan

### case_86 · FLAG
- reason: S18 ad_208@scope_1106 fit=True: requirement "The commuter-story placement must introduce the bar with the train rider visibly holding i" [ad-limit_867]; observation "She is in a subway car with blurred passengers in the background (00:00.0–00:03."; "She holds up one bar."; "A woman with long platinum-blonde hair, wire-frame glasses, gold bracelet and ri"
- flag: S18 ad_208@scope_1106 fit=True: requirement "The commuter-story placement must introduce the bar with the train rider visibly holding i" [ad-limit_867]; observation "She is in a subway car with blurred passengers in the background (00:00.0–00:03."; "She holds up one bar."; "A woman with long platinum-blonde hair, wire-frame glasses, gold bracelet and ri"
- flag: S18 ad_209@scope_1106 fit=False: requirement "The commuter-story placement must introduce the bar with the train rider visibly holding i" [ad-limit_868]; observation ""
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "The full $160 goes to ad_208 in the Northeast: $7.84 per retained order, 6.52% substitution vs the 10% limit, and the subway rider holds the"
- judge (summary only): judge facts_not_in_row: ['ad_209 opening is hand-only bar shot failing commuter-rider ', 'the subway rider holds the bar at 00:01', 'ad_209 cost $2.71 more per order than ad_208']
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, inspect_creative, inspect_creative, get_comparisons, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_87 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "ad_13 is unfunded because its order review is open until 2026-06-05 and it has no limit, so $65 stays unallocated."
- judge (summary only): judge facts_not_in_row: ['13 confirmed orders at $5.99 each', 'ad_12 limit in force', 'order review open until 2026-06-05', 'ad_13 has no limit']
- judge (summary only): E5 judge: question points at ad-limit_77 ("Require at least 11 confirmed outcomes before funding an unproven option") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_1737 ("Count one first paid app order per new customer after an ad-attributed install, ") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_limits, get_limits; 3: draft_plan; 4: submit_plan

### case_88 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['it would read out Jan 31']
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, get_reports, get_reports, get_comparisons; 3: get_limits, inspect_creative; 4: draft_plan; 5: submit_plan

### case_89 · PASS
- reason: all checks pass
- judge (summary only): E5 judge: question points at ad_153 ("the proposed creative edit in Mumbai") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at scope_154 ("Mumbai") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_comparisons, get_reports, get_reports, inspect_creative, inspect_creative; 3: draft_plan; 4: submit_plan

### case_90 · PASS
- reason: all checks pass
- judge (summary only): judge facts_not_in_row: ['Twin Cities iOS']
- judge (summary only): E5 judge: question points at outcome-report_2861 ("net fulfilled featured Apple units") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_2863 ("net fulfilled featured Apple units") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_91 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, get_reports, get_reports, get_comparisons, inspect_creative; 3: inspect_creative, draft_plan; 4: submit_plan

### case_93 · FLAG
- reason: S18 ad_214@scope_1108 fit=True: requirement "The dark device hero is the version cleared under this display inventory." [ad-limit_903]; observation "Two smartphones, both black, shown side by side and slightly overlapping on a pl"
- flag: S18 ad_214@scope_1108 fit=True: requirement "The dark device hero is the version cleared under this display inventory." [ad-limit_903]; observation "Two smartphones, both black, shown side by side and slightly overlapping on a pl"
- flag: S18 ad_215@scope_1108 fit=False: requirement "A silver-device front-and-back render is not approved for this reservation." [ad-limit_904]; observation ""
- judge (summary only): E5 judge: question points at scope_1108 ("The California trade-in placement") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, inspect_creative, inspect_creative, get_comparisons, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_94 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "The breakdown that matters is ad by scope (region/OS)."
- judge (summary only): judge facts_not_in_row: ['region/OS wording for scope breakdown', 'All $150 goes to ad_71 in Nashik web', 'ad_71 in Nashik web is the web scope', '$5.28 more per purchase']
- judge (summary only): E5 judge: question points at delivery_1373 ("Where would the next spend be backed by the most efficient qualified delivery fo") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_2891 ("Count one eligible paid parlour purchase per campaign code, verified by the stor") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_99 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['ad_67 at $5.58 per order is funded at $145 with 4.44% cancel', 'delivery_2004 counts sessions with a partial final day', 'ad_68 costs $1.60 more per order', 'delivery_2004 is not a usable benchmark']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_reports, get_peer_benchmarks, get_limits; 3: draft_plan; 4: submit_plan

### case_100 · PASS
- reason: all checks pass
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_reports, get_limits, get_limits, get_comparisons; 3: inspect_creative, inspect_creative, inspect_creative; 4: draft_plan; 5: submit_plan

### case_101 · FLAG
- reason: S18 ad_102@scope_1113 fit=True: requirement "The participating shops can safely show the Da Hong Pao with Cap only. Use a single served" [ad-limit_650]; observation ""Da Hong Pao tea""; ""tea'ramisu Da Hong Pao Milk tea with Cap""; "One tall cup of milk tea in a light tan/beige colour, with visible ice."; "A second, smaller polaroid shows a close-up of swirled orange and cream liquid."; ""Silky cap & cocoa dusting""
- flag: S18 ad_102@scope_1113 fit=True: requirement "The participating shops can safely show the Da Hong Pao with Cap only. Use a single served" [ad-limit_650]; observation ""Da Hong Pao tea""; ""tea'ramisu Da Hong Pao Milk tea with Cap""; "One tall cup of milk tea in a light tan/beige colour, with visible ice."; "A second, smaller polaroid shows a close-up of swirled orange and cream liquid."; ""Silky cap & cocoa dusting""
- flag: S18 ad_101@scope_1113 fit=False: requirement "Two served drinks or any matcha hero are outside the placement." [ad-limit_653]; observation ""
- judge (summary only): judge facts_not_in_row: ['the final LA note does not allow two drinks or a matcha hero']
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, inspect_creative, inspect_creative, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_102 · PASS
- reason: all checks pass
- judge (summary only): judge facts_not_in_row: ['on 22 final outcomes']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_limits, get_limits; 3: draft_plan; 4: submit_plan

### case_103 · FLAG
- reason: S18 ad_55@scope_1115 fit=True: requirement "Provider-monitoring follow-up only. The artwork must explicitly use provider and model as " [ad-limit_644]; observation "Give Finance a clearer view of connected AI spend across supported providers wit"; "Subhead: "Trace changes by provider and model.""; "Subhead: "Trace changes by provider and model.""; "Request a demo"
- flag: S18 ad_55@scope_1115 fit=True: requirement "Provider-monitoring follow-up only. The artwork must explicitly use provider and model as " [ad-limit_644]; observation "Give Finance a clearer view of connected AI spend across supported providers wit"; "Subhead: "Trace changes by provider and model.""; "Subhead: "Trace changes by provider and model.""; "Request a demo"
- flag: S18 ad_54@scope_1115 fit=False: requirement "The artwork must explicitly use provider and model as the dimensions for tracing AI spend." [ad-limit_647]; observation ""
- judge (summary only): judge facts_not_in_row: ['team/project artwork']
- judge (summary only): E5 judge: question points at scope_1115 ("Northeast Ramp follow-up") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, inspect_creative, inspect_creative, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_106 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['ad_118 gets nothing because the budget is used up', 'Anker delivery_2014 counts AeroClip orders over a different ']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_reports, get_peer_benchmarks; 3: inspect_creative, inspect_creative, get_comparisons; 4: draft_plan; 5: submit_plan

### case_107 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['The audit shows a clean single-variable test', 'so the group-chats caption line carries forward and no rerun']
- trace steps: 1: get_case, get_candidates; 2: get_comparisons, get_reports, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_109 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "ad_58 settled at 0 outcomes on $271.52, so it is unfunded and a follow-up creative test is proposed."
- judge (summary only): judge facts_not_in_row: ['ad_58 settled at 0 outcomes on $271.52', '$7.33 per cross-post', '10.11% failure', '$67 ad limit']
- judge (summary only): E5 judge: question points at ad_58 ("Recommend a follow-up creative test for ad_58 only if the current cohort has a s") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_1762 ("the current cohort has a settled count of zero") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_limits, get_comparisons; 3: inspect_creative; 4: draft_plan; 5: submit_plan

### case_111 · PASS
- reason: all checks pass
- judge (summary only): E5 judge: question points at outcome-report_1774 ("first verified assigned workflows after install") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at secondary-report_946 ("workflow verification failure rate") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_112 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "All $120 goes to ad_172 in Hyderabad at $3.85 per order vs $7.71 for ad_85, with an 8.85% failure rate under the 10% limit."
- judge (summary only): judge facts_not_in_row: ['Pune (scope_205) is ineligible']
- judge (summary only): E5 judge: question points at ad_172 ("The account team credits a single creative edit for the improvement in first pai") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at scope_204 ("where could we repeat it?") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_comparisons, inspect_creative, inspect_creative, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_113 · PASS
- reason: all checks pass
- judge (summary only): judge facts_not_in_row: ['results land 2026-04-11', '04-10 deadline']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_reports, get_limits, get_limits, get_comparisons; 3: inspect_creative, inspect_creative, get_limits; 4: draft_plan; 5: submit_plan; 6: draft_plan; 7: submit_plan

### case_114 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "All $160 goes to ad_81 in Atlanta: $5.43 per fulfilled first order from 21 final outcomes"
- judge (summary only): judge facts_not_in_row: ['ad_82 also qualifies', 'ad_82 costs $9.51 per order', 'budget was used up', 'ad_81 outcome count 21 is final']
- judge (summary only): E5 judge: question points at outcome-report_1783 ("Count one paid and fulfilled first grocery order per eligible customer.") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad-limit_80 ("Require at least 10 confirmed outcomes before funding an unproven option.") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_limits, get_limits; 3: draft_plan; 4: submit_plan

### case_115 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "The next $125 release starts 12-21, after the deadline."
- judge (summary only): judge facts_not_in_row: ['ad-limit_155 is the $125 limit in force since 2026-12-16', 'ad-limit_156 next $125 release for ad_09 effective 2026-12-2', 'ad-limit_154 provisional limit superseded by ad-limit_155', 'ad_11 in Chicago has a $62 ad limit in force since 2026-12-1']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_limits, get_limits; 3: draft_plan; 4: submit_plan

### case_116 · FLAG
- reason: S12 ad_72@scope_373 $150 in a NULL-cap scope with no ad limit (untested by gold)
- flag: S12 ad_72@scope_373 $150 in a NULL-cap scope with no ad limit (untested by gold)
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['ad_71 meets the cap (8.0%)', 'costs $3.26 more per purchase']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_117 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "The OS breakdown matters: ad_23 is cheapest on web ($3.32) but web's cap is $0, while on iOS ad_21 costs $4.10 vs ad_23's $7.75."
- judge (summary only): judge facts_not_in_row: ['ad_23 on iOS is 81 confirmed claims at $7.75 each, which is ', 'web is scope_707 with a $0 cap, which the evidence states bu', 'ad_21 on iOS costs $4.10 per claim; the metric row shows 4.1', 'rejections at 4.92% are described as under 8%; the evidence ']
- judge (summary only): E5 judge: question points at delivery_1396 ("Where would the next spend be backed by the most efficient qualified delivery") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at scope_707 ("Explain which breakdown matters.") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_118 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "Fund ad_38 in California with $77, its in-force limit: 10 confirmed estimates at $10.39 each, invalid rate 5.49% under 8%."
- judge (summary only): judge facts_not_in_row: ['ad_38 has 10 confirmed estimates at $10.39 each', 'invalid rate 5.49% for ad_38', 'ad_37 outcomes under review until 11-09, after the deadline']
- judge (summary only): E5 judge: question points at outcome-report_1792 ("first completed trade-in estimate for a supported device and condition") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad-limit_81 ("Require at least 8 confirmed outcomes before funding an unproven option.") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_limits; 3: draft_plan; 4: submit_plan

### case_119 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "ad_54 settled at 0 attended demos, so it is unfunded and gets a follow-up CTA test."
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_limits, get_comparisons; 3: inspect_creative, inspect_creative; 4: draft_plan; 5: submit_plan

### case_121 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "Fund ad_92 in California at its signed $52 limit (7.55% returns) and ad_93 in New York at the $70 cap (8.16%)."
- judge (summary only): judge facts_not_in_row: ['No review date was stated for the test.']
- judge (summary only): E5 judge: question points at scope_319 ("California") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at scope_320 ("New York") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad-limit_58 ("Use the mature evidence to fund the approved rollout placements in California an") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad_93 ("Assess a separate test slot in California using the balance after those rollout ") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_reports, get_limits, get_limits, get_comparisons; 3: inspect_creative, inspect_creative; 4: draft_plan; 5: submit_plan

### case_122 · PASS
- reason: all checks pass
- judge (summary only): E5 judge: question points at ad-limit_66 ("any stated review date") but the records ask omits it (not cited)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_reports, get_limits, get_comparisons, inspect_creative, inspect_creative; 3: draft_plan; 4: submit_plan

### case_123 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): E5 judge: question points at scope_218 ("where could we repeat it?") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_comparisons, get_reports, get_reports, inspect_creative, inspect_creative; 3: draft_plan; 4: submit_plan

### case_124 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "Fund ad_114 in Northeast at its $72 limit ($9.10 per verified project, 7.48% failure under 10%); $73 stays unallocated."
- judge (summary only): judge facts_not_in_row: ['ad_113 settled at 0 verified outcomes', 'a follow-up creative test is proposed']
- judge (summary only): E5 judge: question points at ad-limit_83 ("revise the next creative") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_1812 ("verified first published working projects") but the records ask omits it (not cited)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_comparisons, get_limits, get_reports; 3: inspect_creative, inspect_creative; 4: draft_plan; 5: submit_plan

### case_126 · FLAG
- reason: S18 ad_199@scope_1120 fit=True: requirement "The awareness slot requires the original group-chat problem to be visible before introduci" [ad-limit_807]; observation "Below it is a white group-chat card with the header "Damson & Rye crew · 10" and"
- flag: S18 ad_199@scope_1120 fit=True: requirement "The awareness slot requires the original group-chat problem to be visible before introduci" [ad-limit_807]; observation "Below it is a white group-chat card with the header "Damson & Rye crew · 10" and"
- flag: S18 ad_198@scope_1120 fit=False: requirement "Apply the limit to the footage that actually played in this placement." [ad-limit_808]; observation ""
- judge (summary only): E5 judge: question points at ad-limit_807 ("current handoff") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at video-segment_543 ("the portion that actually ran") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at video-segment_546 ("cite the specific timestamp, image detail, or line of copy") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, inspect_creative, inspect_creative, get_comparisons, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_127 · FLAG
- reason: S18 ad_197@scope_1122 fit=False: requirement "Reserve only the unpriced bring-your-own-phone creative with the “Same phones” proposition" [ad-limit_796]; observation ""
- flag: S18 ad_197@scope_1122 fit=False: requirement "Reserve only the unpriced bring-your-own-phone creative with the “Same phones” proposition" [ad-limit_796]; observation ""
- flag: S18 ad_196@scope_1122 fit=False: requirement "Reserve only the unpriced bring-your-own-phone creative with the “Same phones” proposition" [ad-limit_795]; observation ""
- judge (summary only): judge supports_plan=partly
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, inspect_creative, inspect_creative, get_comparisons, get_reports; 3: inspect_creative, get_reports; 4: draft_plan; 5: submit_plan

### case_128 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "All $125 goes to control ad_09 in Twin Cities: 91 confirmed units, 5.49% late rate, under the 6% limit."
- judge (summary only): judge facts_not_in_row: ['the edited ad_145 had 63 more units']
- judge (summary only): E5 judge: question points at outcome-report_1120 ("net fulfilled featured Apple units") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_1122 ("Count individual featured Apple units that were paid for and fulfilled, with can") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_comparisons, get_reports, get_reports, get_limits; 3: draft_plan; 4: submit_plan

### case_129 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "Fund ad_25 with $70, its in-force limit ($9.84 per confirmed download, 11 outcomes, 5.83% failed delivery vs 8% limit)."
- judge (summary only): judge facts_not_in_row: ['ad_24 downloads are under open review with no limit in force', '$70 stays unallocated']
- judge (summary only): E5 judge: question points at ad-limit_84 ("Can we commit the last $140 today?") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_1819 ("Credit one download per eligible person when delivery of the guide advertised to") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at delivery_896 ("Require at least 9 confirmed outcomes before funding an unproven option.") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_limits, get_limits; 3: draft_plan; 4: submit_plan

### case_131 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "I put all $125 into ad_09 in the Twin Cities: 200 confirmed net units, 2.7% late rate vs the 6% limit."
- judge (summary only): judge facts_not_in_row: ["Best Buy's delivery_2024 counts Garmin units, not Apple unit"]
- judge (summary only): E5 judge: question points at outcome-report_4246 ("Count individual featured Apple units that were paid for and fulfilled, with can") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_reports, get_peer_benchmarks; 3: inspect_creative, inspect_creative, inspect_creative; 4: draft_plan; 5: submit_plan; 6: submit_plan

### case_132 · FLAG
- reason: S18 ad_09@scope_1127 fit=True: requirement "Placement approval requires the shipped creative to use Apple Watch close-up." [case_132]; observation "One watch is turned to show its back sensor, which is lit green. The other faces"
- flag: S18 ad_09@scope_1127 fit=True: requirement "Placement approval requires the shipped creative to use Apple Watch close-up." [case_132]; observation "One watch is turned to show its back sensor, which is lit green. The other faces"
- flag: S18 ad_11@scope_1127 fit=False: requirement "Placement approval requires the shipped creative to use Apple Watch close-up." [case_132]; observation ""
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['ad_09 is a static image of an Apple Watch Series 12 close-up', 'ad_11 shows AirPods Max 2 with no Apple Watch', 'No ad or test covers holiday pickup']
- judge (summary only): E5 judge: question points at ad_145 ("Should holiday pickup availability lead the ad?") but the records ask omits it (not cited)
- judge (summary only): E5 judge: question points at outcome-report_4255 ("Count individual featured Apple units that were paid for and fulfilled, with can") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, inspect_creative, inspect_creative, get_reports, get_reports, get_comparisons; 3: draft_plan; 4: submit_plan

### case_133 · PASS
- reason: all checks pass
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_reports, get_peer_benchmarks; 3: get_limits, draft_plan; 4: submit_plan

### case_134 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['ad_148 opening line and CTA are the treatment changes, which', 'West Midlands is ineligible so result cannot be repeated the']
- judge (summary only): E5 judge: question points at delivery_547 ("The account team credits a single creative edit for the improvement in confirmed") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at scope_143 ("where could we repeat it?") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_comparisons, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_135 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "All $135 goes to ad_61 in US Eastern at $5.72 per cross-post vs $7.48, failure rate 9.3% under 12%."
- judge (summary only): judge facts_not_in_row: ['signed review excluded one-channel and repeat runs', 'failure rate 9.3% under 12%', 'Sydney is ineligible']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_138 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "I funded ad_21 in London ($58, its signed limit) and ad_23 in West Midlands ($77)."
- judge (summary only): judge facts_not_in_row: ['its signed limit', 'ad_23 in London was rejected because its 10.17% rejection ra', 'which can settle by 2026-12-13', '2-arm London test at $23 per arm']
- judge (summary only): E5 judge: question points at ad-limit_22 ("Price the London video experiment from the signed production note") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad_21 ("an earlier prompt to find a participating poster") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at scope_295 ("Fund the supported London and West Midlands rollout first.") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, get_reports, get_reports, get_comparisons, get_limits; 3: inspect_creative; 4: draft_plan; 5: submit_plan

### case_139 · PASS
- reason: all checks pass
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_limits; 3: draft_plan; 4: submit_plan

### case_140 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['delivery_2035 reports only engaged sessions with a partial l', 'ad_114 costs $1.39 more per outcome']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_peer_benchmarks, get_limits; 3: draft_plan; 4: submit_plan

### case_141 · PASS
- reason: all checks pass
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_142 · PASS
- reason: all checks pass
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_reports, get_peer_benchmarks; 3: draft_plan; 4: submit_plan

### case_143 · PASS
- reason: all checks pass
- judge (summary only): judge facts_not_in_row: ['The $145 limit effective 2026-02-08 is not in force yet']
- judge (summary only): E5 judge: question points at ad-limit_500 ("next week’s budget") but the records ask omits it (not cited)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, get_comparisons, get_reports, get_reports; 3: inspect_creative, inspect_creative; 4: draft_plan; 5: submit_plan

### case_145 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['only one block is allowed']
- judge (summary only): E5 judge: question points at ad-limit_749 ("The reservations are full-budget alternatives.") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad-limit_751 ("The reservations are full-budget alternatives.") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, get_reports, get_reports; 3: draft_plan; 4: submit_plan; 5: submit_plan

### case_147 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): E5 judge: question points at outcome-report_1848 ("Count one attended Token Spend Management demo per qualifying company") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_1850 ("Count one attended Token Spend Management demo per qualifying company") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_148 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "Fund ad_47 West Coast $60 (its in-force limit; $8.28/download, 5.73% failed delivery under 8%)."
- judge (summary only): judge facts_not_in_row: ['$120 release starts 2026-08-24, after the deadline', '2026-08-23 deadline', '$0 ad limit in force since 2026-08-19 for ad_46']
- judge (summary only): E5 judge: question points at scope_722 ("Which additional spend can we actually use") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad-limit_182 ("before the next operating cutoff") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_149 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "All $120 goes to ad_131 in Texas: $5.82 per verified publish from 19 final outcomes"
- judge (summary only): judge facts_not_in_row: ['19 final outcomes', 'ad_132 also qualifies', '$5.23 more', 'ad_132 gets no room because of cost']
- judge (summary only): E5 judge: question points at ad-limit_86 ("Can we commit the last $120 today?") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad-limit_86 ("Require at least 8 confirmed outcomes before funding an unproven option.") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_limits, get_reports; 3: get_limits; 4: draft_plan; 5: submit_plan

### case_150 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "Both caps are full, so ad_51 gets nothing in the Northeast and $28 is left unspent."
- judge (summary only): judge facts_not_in_row: ["The deck's 184 outcomes actually came from ad_50, not ad_51", 'ad_50 gets $62 in the Northeast (net value $4194.8, late rat', 'ad_51 gets $35 in the Midwest (5.43%)']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_reports, get_limits, get_comparisons; 3: draft_plan; 4: submit_plan

### case_151 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['ad_123 net value $4162.76 and 9.0% return rate are from outc', 'Massachusetts is ineligible']
- judge (summary only): E5 judge: question points at scope_394 ("Use paid, fulfilled orders for a featured Coastal Collection product after accou") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_152 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "All $150 goes to ad_33 in Mumbai at $3.29 per retained order with a 6.06% return rate (limit 10%)."
- judge (summary only): judge facts_not_in_row: ['delivery_2043 only counts outbound clicks in an ineligible s', 'ad_34 ($4.11) is unfunded because no budget is left']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_peer_benchmarks, get_reports; 3: draft_plan; 4: submit_plan

### case_153 · PASS
- reason: all checks pass
- judge (summary only): E5 judge: question points at ad-limit_43 ("approved rollout placements in Northeast") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at scope_309 ("a separate test slot in Northeast") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, get_reports, get_reports, get_comparisons, inspect_creative; 3: inspect_creative; 4: draft_plan; 5: submit_plan

### case_155 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['ad_124 was not funded because the budget ran out']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_156 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "The deck's 187 units belong to ad_09, not ad_11; ad_11 had 121 in Twin Cities."
- judge (summary only): judge facts_not_in_row: ['the 187 units belong to ad_09 rather than ad_11 per the deck', '$28 stays unallocated because the scope caps leave no room', 'ad_09 in Twin Cities is capped at $62 by an ad limit']
- judge (summary only): E5 judge: question points at outcome-report_2984 ("Which version should we fund") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad-limit_186 ("Use the available room in each approved market where the delivery-level results ") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_reports, get_limits, get_limits; 3: draft_plan; 4: submit_plan

### case_157 · FLAG
- reason: S18 ad_98@scope_1141 fit=True: requirement "Placement approval requires the shipped creative to use first app order browsing wording a" [case_157]; observation "Open the app to browse what’s available and place your first app order."; "She holds one black smartphone with a glossy finish in her right hand."
- flag: S18 ad_98@scope_1141 fit=True: requirement "Placement approval requires the shipped creative to use first app order browsing wording a" [case_157]; observation "Open the app to browse what’s available and place your first app order."; "She holds one black smartphone with a glossy finish in her right hand."
- flag: S18 ad_97@scope_1141 fit=False: requirement "Placement approval requires the shipped creative to use first app order browsing wording a" [case_157]; observation ""
- judge (summary only): judge supports_plan=partly
- judge (summary only): E5 judge: question points at outcome-report_4297 ("Use the first paid app order after an ad-attributed new install, once the order ") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, inspect_creative, inspect_creative, get_comparisons, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_158 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "net value $3843.07 vs $3403.07 for ad_124 ($440 more) at signed per-unit contributions"
- judge (summary only): judge facts_not_in_row: ['net value $3843.07 and $3403.07 computed at signed per-unit ', 'ad_124 is unfunded because the block is used up']
- judge (summary only): E5 judge: question points at scope_1387 ("We can run one more $155 block for Bose") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_limits; 3: draft_plan; 4: submit_plan

### case_160 · PASS
- reason: all checks pass
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_peer_benchmarks, get_limits; 3: inspect_creative, inspect_creative; 4: draft_plan; 5: submit_plan

### case_161 · PASS
- reason: all checks pass
- trace steps: 1: get_case, get_candidates; 2: get_comparisons, get_reports, get_reports, get_reports; 3: inspect_creative, inspect_creative; 4: draft_plan; 5: submit_plan

### case_162 · FLAG
- reason: S18 ad_75@scope_1146 fit=True: requirement "The consideration page uses Learn More and needs the caption to ask how the exact electric" [ad-limit_686]; observation "Learn More"; "Could the Kangoo E-Tech electric work for your next route?"; ""RENAULT KANGOO VAN" appears in white uppercase letters at the upper left, split"
- flag: S18 ad_75@scope_1146 fit=True: requirement "The consideration page uses Learn More and needs the caption to ask how the exact electric" [ad-limit_686]; observation "Learn More"; "Could the Kangoo E-Tech electric work for your next route?"; ""RENAULT KANGOO VAN" appears in white uppercase letters at the upper left, split"
- flag: S18 ad_76@scope_1146 fit=False: requirement "The consideration page uses Learn More and needs the caption to ask how the exact electric" [ad-limit_689]; observation ""
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "It must keep its Learn More button and the caption asking if the E-Tech works for your route."
- judge (summary only): judge facts_not_in_row: ['ad-limit_686 requires the caption to ask how the exact elect', 'ad-limit_686 says the picture may carry the gene...', '$6.33 per attended E-Tech drive is computed from $455.64 ove', 'ad_76 Book Now button suits the separate dealer-calendar pla']
- judge (summary only): E5 judge: question points at scope_1146 ("Greater London") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, inspect_creative, inspect_creative, get_reports, get_reports; 3: draft_plan; 4: submit_plan; 5: submit_plan

### case_164 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['latest signed seven-day reconciliation replaces earlier snap', 'delivery dashboard has a newer result than the eligibility t', 'account counts one eligible request per household within sev', 'ad_01 outcome-report_1879 is the signed reconciliation of 23']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_165 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['within the shared $125 cap', 'because no test budget is left']
- judge (summary only): E5 judge: question points at ad-limit_504 ("How many dollars can go into next week’s budget") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, get_comparisons, get_reports, get_reports; 3: inspect_creative, inspect_creative; 4: draft_plan; 5: submit_plan

### case_166 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['ad_179 spend and outcomes are the Northeast figures; the rat', 'the copy change is credited as the cause of the improvement ']
- judge (summary only): E5 judge: question points at ad_179 ("What can we claim and where could we repeat it?") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_1396 ("single creative edit for the improvement in verified first published working pro") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at scope_224 ("where could we repeat it?") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_comparisons, get_reports, get_reports, inspect_creative, inspect_creative; 3: draft_plan; 4: submit_plan

### case_168 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['ad_29 ran in Dallas–Fort Worth on 2026-02-25 and spent $558.', 'ad_28 had 0 settled outcomes on $470.7']
- judge (summary only): E5 judge: question points at scope_404 ("households with four active lines and completed ports") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad_28 ("the next creative after a disappointing launch") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad-limit_87 ("What can we commit now") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_limits, get_comparisons; 3: inspect_creative; 4: draft_plan; 5: submit_plan

### case_169 · PASS
- reason: all checks pass
- judge (summary only): E5 judge: question points at outcome-report_3007 ("unique confirmed AI factory guide downloads") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_3009 ("unique confirmed AI factory guide downloads") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_3011 ("unique confirmed AI factory guide downloads") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_3013 ("unique confirmed AI factory guide downloads") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_3015 ("unique confirmed AI factory guide downloads") but the records ask omits it (not cited)
- judge (summary only): E5 judge: question points at outcome-report_3017 ("unique confirmed AI factory guide downloads") but the records ask omits it (not cited)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_170 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['Square ad_110 is a valid peer', 'delivery_2057 extract has 2140 outbound clicks and 90 verifi', "US Pacific isn't eligible"]
- judge (summary only): E5 judge: question points at outcome-report_4316 ("Credit the merchant’s first completed checkout on the assigned Payment Link in t") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_peer_benchmarks, get_reports; 3: get_limits, inspect_creative, inspect_creative, get_comparisons; 4: draft_plan; 5: submit_plan

### case_171 · FLAG
- reason: S18 ad_68@scope_1151 fit=False: requirement "Placement approval requires the shipped creative to use weekend retailer availability mult" [case_171]; observation ""
- flag: S18 ad_68@scope_1151 fit=False: requirement "Placement approval requires the shipped creative to use weekend retailer availability mult" [case_171]; observation ""
- flag: S18 ad_67@scope_1151 fit=False: requirement "Placement approval requires the shipped creative to use weekend retailer availability mult" [case_171]; observation ""
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "The $145 is left unspent."
- judge (summary only): judge facts_not_in_row: ['both ads cost $4.60 per order', 'cancellations under 8% (5% and 6%)', 'Neither video shows weekend retailer availability for the mu']
- judge (summary only): E5 judge: question points at scope_1151 ("under the placement review") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, inspect_creative, inspect_creative, get_comparisons, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_172 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['its settled count is 0 outcomes']
- judge (summary only): E5 judge: question points at ad-limit_88 ("What can we commit now") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_limits, get_comparisons; 3: inspect_creative, inspect_creative; 4: draft_plan; 5: submit_plan; 6: submit_plan

### case_173 · PASS
- reason: all checks pass
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_175 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "All $130 goes to ad_140 in Northeast Android (scope_742), the only eligible scope."
- judge (summary only): judge facts_not_in_row: ['Northeast Android label for scope_742', 'iOS and West Coast scopes are ineligible', 'ad_139 costs $6.64 per verified first workflow with 10.0% fa', 'ad_140 failure rate 10.0%']
- judge (summary only): E5 judge: question points at scope_742 ("Where would the next spend be backed by the most efficient qualified delivery") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_176 · PASS
- reason: all checks pass
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_reports, get_peer_benchmarks, get_limits; 3: inspect_creative, inspect_creative, get_comparisons; 4: draft_plan; 5: submit_plan

### case_177 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "ad_51 ($218.32, 13 outcomes, 5.68%) also qualifies but gets nothing because the budget is used up."
- judge (summary only): judge facts_not_in_row: ['22 final retained orders']
- judge (summary only): E5 judge: question points at outcome-report_1909 ("eligible playsets that customers keep through the return window") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_1910 ("eligible playsets that customers keep through the return window") but the records ask omits it (not cited)
- judge (summary only): E5 judge: question points at outcome-report_1911 ("eligible playsets that customers keep through the return window") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_limits, get_limits; 3: draft_plan; 4: submit_plan

### case_178 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['The OS breakdown matters', 'ad_47 is cheapest on web ($3.81)', 'ad_46 on iOS']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_reports, get_reports; 3: submit_plan; 4: submit_plan

### case_179 · FLAG
- reason: S12 ad_09@scope_409 $125 in a NULL-cap scope with no ad limit (untested by gold)
- flag: S12 ad_09@scope_409 $125 in a NULL-cap scope with no ad limit (untested by gold)
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "ad_11 (4%) is fundable but ranks lower"
- judge (summary only): judge facts_not_in_row: ['late gift rate 6.0% meeting the 6% cap']
- judge (summary only): E5 judge: question points at scope_409 ("Which creative earns the next $125") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_180 · PASS
- reason: all checks pass
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: draft_plan; 4: submit_plan; 5: submit_plan

### case_182 · PASS
- reason: all checks pass
- judge (summary only): E5 judge: question points at scope_307 ("Northeast") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at scope_308 ("West Coast") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad-limit_40 ("approved rollout placements in Northeast and West Coast up to their applicable c") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, get_reports, get_reports, get_reports, get_comparisons; 3: inspect_creative, inspect_creative; 4: draft_plan; 5: submit_plan

### case_183 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "The OS breakdown matters: ad_51 leads on web ($3449.58) but web's cap is $0, so all $125 goes to ad_50 on iOS ($2825.58 net, 3.57% late vs 8"
- judge (summary only): judge facts_not_in_row: ["web's cap is $0", 'iOS', 'ad_51 leads on web', 'Midwest is ineligible']
- judge (summary only): E5 judge: question points at scope_749 ("Where would the next spend be backed by the most efficient qualified delivery") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_limits; 3: draft_plan; 4: submit_plan

### case_184 · PASS
- reason: all checks pass
- judge (summary only): E5 judge: question points at outcome-report_1312 ("Count one attended Kangoo E-Tech test drive in the featured trim per eligible bu") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_1314 ("What can we claim") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at scope_197 ("where could we repeat it") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_comparisons, get_reports, get_reports, inspect_creative, inspect_creative; 3: draft_plan; 4: submit_plan

### case_188 · FLAG
- reason: S18 ad_34@scope_1156 fit=True: requirement "The paid unit accepts exactly one image. Show a real hand holding the dark-red case and ke" [ad-limit_662]; observation "Single static image"; "The case is burgundy/deep red with a matte finish"; "a raised, framed camera surround showing three lenses and a flash"; "One smartphone in a protective case, held in her right hand with the back facing"
- flag: S18 ad_34@scope_1156 fit=True: requirement "The paid unit accepts exactly one image. Show a real hand holding the dark-red case and ke" [ad-limit_662]; observation "Single static image"; "The case is burgundy/deep red with a matte finish"; "a raised, framed camera surround showing three lenses and a flash"; "One smartphone in a protective case, held in her right hand with the back facing"
- flag: S18 ad_33@scope_1156 fit=False: requirement "The paid unit accepts exactly one image. Show a real hand holding the dark-red case and ke" [ad-limit_665]; observation ""
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "ad_33's multi-image gallery fails the one-image sign-off"
- judge (summary only): judge facts_not_in_row: ['$118 signed cap', "ad_33's multi-image gallery fails the one-image sign-off", 'dark-red case']
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, inspect_creative, inspect_creative, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_189 · PASS
- reason: all checks pass
- judge (summary only): E5 judge: question points at scope_415 ("Northeast workflow") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at secondary-report_2517 ("even if reconciliation is pending") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_190 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['ad_102 in scope_1159 metric values 4.33 and 4.35 and 10/230 ', 'ad_101 cost per order $5.48 with nothing left after $135 all']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_reports, get_peer_benchmarks, get_limits; 3: inspect_creative, inspect_creative, inspect_creative; 4: draft_plan; 5: submit_plan

### case_191 · PASS
- reason: all checks pass
- judge (summary only): E5 judge: question points at ad-limit_202 ("before the next operating cutoff") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_192 · FLAG
- reason: S18 ad_201@scope_1161 fit=True: requirement "The fit placement requires a side-on view that makes the position of the blue open-ear cli" [ad-limit_826]; observation "**00:34.6:** Close side view of the woman in pink, showing a blue earbud and the"
- flag: S18 ad_201@scope_1161 fit=True: requirement "The fit placement requires a side-on view that makes the position of the blue open-ear cli" [ad-limit_826]; observation "**00:34.6:** Close side view of the woman in pink, showing a blue earbud and the"
- flag: S18 ad_200@scope_1161 fit=False: requirement "The fit placement requires a side-on view that makes the position of the blue open-ear cli" [ad-limit_825]; observation ""
- judge (summary only): E5 judge: question points at video-segment_563 ("actual clips") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, inspect_creative, inspect_creative, get_comparisons, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_193 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['ad_102 at $3.92 per fulfilled order is the Los Angeles eligi', 'ad_101 costs $1.05 more per order']
- judge (summary only): E5 judge: question points at outcome-report_4360 ("Count a paid order for a featured tiramisu drink once it is fulfilled and count ") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_peer_benchmarks, get_limits; 3: inspect_creative, inspect_creative, inspect_creative; 4: draft_plan; 5: submit_plan

### case_195 · PASS
- reason: all checks pass
- judge (summary only): E5 judge: question points at ad-limit_506 ("Give the current rollout allocation") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad-limit_507 ("Give the current rollout allocation") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_reports, get_limits, get_limits, get_comparisons; 3: inspect_creative, inspect_creative, inspect_creative; 4: draft_plan; 5: submit_plan

### case_196 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "ad_81 was left unfunded because the budget was used up; Chicago is ineligible."
- judge (summary only): judge facts_not_in_row: ['Chicago is ineligible']
- judge (summary only): E5 judge: question points at scope_198 ("Can the team apply the proposed creative edit in Atlanta before the next flight?") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_1318 ("fulfilled first grocery orders") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_1320 ("Count one paid and fulfilled first grocery order per eligible customer.") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_comparisons, get_reports, get_reports, get_limits; 3: draft_plan; 4: submit_plan

### case_197 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "ad_76 projects 12 more; engine booking is shown, rest unallocated."
- judge (summary only): judge facts_not_in_row: ['ad_75 $69 block ≈20 drives', 'ad_76 $142 block ≈32 drives', 'ad_76 projects 12 more']
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, get_reports, get_reports; 3: draft_plan; 4: inspect_creative, inspect_creative; 5: draft_plan; 6: submit_plan

### case_198 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['ad_81 in Atlanta had fulfilled first orders at $3.99 each (3', 'ad_82 gets nothing as budget is exhausted']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_peer_benchmarks, get_limits; 3: draft_plan; 4: submit_plan

### case_199 · PASS
- reason: all checks pass
- judge (summary only): judge facts_not_in_row: ['after returns and wrong-SKU exclusions']
- judge (summary only): E5 judge: question points at outcome-report_1944 ("orders placed") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_1946 ("orders placed") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_1947 ("the final result") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_1948 ("the final result") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_200 · PASS
- reason: all checks pass
- judge (summary only): E5 judge: question points at outcome-report_1324 ("fulfilled first grocery orders") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_1326 ("fulfilled first grocery orders") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_comparisons, get_reports, get_reports, inspect_creative, inspect_creative, get_limits; 3: draft_plan; 4: submit_plan

### case_201 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_reports, get_limits, get_comparisons; 3: draft_plan; 4: submit_plan

### case_202 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "All $125 goes to ad_09 in Twin Cities, which had the most net units at 3.85% late fulfillment (limit 6%). ad_11 (75 units) got nothing becau"
- judge (summary only): judge facts_not_in_row: ['ad_11 got nothing because the budget was used up']
- judge (summary only): E5 judge: question points at outcome-report_1952 ("Count individual featured Apple units that were paid for and fulfilled, with can") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_1954 ("Count individual featured Apple units that were paid for and fulfilled, with can") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_205 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): E5 judge: question points at ad-limit_510 ("Give the current rollout allocation") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_limits, get_limits, get_comparisons; 3: inspect_creative, inspect_creative; 4: draft_plan; 5: submit_plan

### case_207 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "ad_131 ($5.82, 8.33% failure) and ad_132 ($8.15, 6.94%) both meet the 10% limit, but the in-force $105 shared cap bounds combined spend belo"
- judge (summary only): judge facts_not_in_row: ['The $128 cap and future $120 limit are not in force.', 'The copy-order test waits for approval.']
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, get_comparisons, get_reports, get_reports; 3: inspect_creative, inspect_creative; 4: draft_plan; 5: submit_plan; 6: submit_plan

### case_208 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "The OS breakdown matters: ad_29 is cheapest on web ($4.73) but scope_767 has a $0 cap."
- judge (summary only): judge facts_not_in_row: ['ad_29 on web scope_767: $4.73 per household', 'scope_767 has a $0 cap', 'ad_28 on iOS failure 5.71% ≤ 10%', 'ad_28 on iOS beats ad_29 on iOS ($8.78)']
- judge (summary only): E5 judge: question points at scope_766 ("four distinct lines are active") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at scope_766 ("four active lines and completed ports") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at scope_766 ("Explain which breakdown matters") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad_28 ("the most efficient qualified delivery") but the records ask omits it (not cited)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_reports; 3: submit_plan

### case_209 · PASS
- reason: all checks pass
- judge (summary only): judge facts_not_in_row: ['secondary-report_2507 (ad_54, reported 2026-01-11) is an old']
- judge (summary only): E5 judge: question points at outcome-report_1966 ("attended Token Spend Management demos") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_1968 ("attended Token Spend Management demos") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at secondary-report_2506 ("audited bookings") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at secondary-report_2508 ("audited bookings") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_210 · PASS
- reason: all checks pass
- judge (summary only): E5 judge: question points at outcome-report_1975 ("after a disappointing launch for first submitted reviews of passing agent change") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_1979 ("current cohort has a settled count of zero") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_limits, get_reports; 3: draft_plan; 4: submit_plan

### case_211 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['The iOS scope is capped at $0']
- judge (summary only): E5 judge: question points at delivery_1492 ("Explain which breakdown matters") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_3141 ("retained eligible playsets") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_212 · PASS
- reason: all checks pass
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_reports, get_reports, get_reports, get_comparisons; 3: draft_plan; 4: submit_plan

### case_213 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "The breakdown that matters is confirmed cross-posts, not scheduled posts."
- judge (summary only): judge facts_not_in_row: ['ad_61 gets nothing because the budget is used up', 'the only eligible scope', '$3.67 per confirmed two-channel cross-post', '9.71% failure rate']
- judge (summary only): E5 judge: question points at scope_774 ("Where would the next spend be backed by the most efficient qualified delivery") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_3154 ("first verified two-channel cross-posts") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_3156 ("first verified two-channel cross-posts") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: submit_plan

### case_214 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "The breakdown that matters is qualified orders, not orders started."
- judge (summary only): judge facts_not_in_row: ['ad_86 Hyderabad Android spend of $956.3 on 2026-04-19', 'iOS and Pune scopes are ineligible', 'All $120 goes to ad_86 in Hyderabad Android (scope_778), the']
- judge (summary only): E5 judge: question points at scope_778 ("Where would the next spend be backed by the most efficient qualified delivery") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_3172 ("first paid delivered eligible app order") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at delivery_1508 ("Explain which breakdown matters.") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_215 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "All $160 goes to ad_82 in Atlanta web at $4.17 per fulfilled first order, with 7.55% substitution, under the 10% limit."
- judge (summary only): judge facts_not_in_row: ['ad_82 in Atlanta web', 'ad_81 costs $9.60 per order, $5.43 more']
- judge (summary only): E5 judge: question points at scope_781 ("Where would the next spend be backed by the most efficient qualified delivery") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_3180 ("Count one paid and fulfilled first grocery order per eligible customer.") but the records ask omits it (not cited)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_216 · FLAG
- reason: S18 ad_195@scope_1169 fit=True: requirement "The “Samsung presents” introduction must be visible in the served window." [ad-limit_783]; observation "White overlay text reads "SAMSUNG" with "presents" beneath it."
- flag: S18 ad_195@scope_1169 fit=True: requirement "The “Samsung presents” introduction must be visible in the served window." [ad-limit_783]; observation "White overlay text reads "SAMSUNG" with "presents" beneath it."
- flag: S18 ad_194@scope_1169 fit=False: requirement "The “Samsung presents” introduction must be visible in the served window." [ad-limit_784]; observation ""
- judge (summary only): judge supports_plan=partly
- judge (summary only): E5 judge: question points at video-segment_522 ("video playback window") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad-limit_783 ("current brief for the placement") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, inspect_creative, inspect_creative, get_comparisons, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_217 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_peer_benchmarks, get_limits; 3: draft_plan; 4: submit_plan

### case_218 · PASS
- reason: all checks pass
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_219 · FAIL
- reason: R2 ab-test_219: finding does not state pooled number(s) ['arm_01 8.73', 'arm_02 8.89']
- failed: R2 ab-test_219: finding does not state pooled number(s) ['arm_01 8.73', 'arm_02 8.89']
- trace steps: 1: get_case, get_candidates; 2: get_comparisons, get_reports, get_reports, inspect_creative, inspect_creative; 3: draft_plan; 4: submit_plan

### case_221 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['The $115 shared cap is flagged', 'the engine did not apply it', 'The cue test waits for approval']
- judge (summary only): E5 judge: question points at ad_140 ("how would you test the second variant later") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, get_comparisons, get_reports, get_reports; 3: inspect_creative, inspect_creative, draft_plan; 4: draft_plan; 5: submit_plan

### case_222 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ["I can't fund it or apply the edit yet", 'late-delivery rate is pending until 12-23', 'after the 12-22 deadline']
- judge (summary only): E5 judge: question points at outcome-report_1236 ("Count paid, fulfilled orders for eligible playsets that customers keep through t") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_1238 ("Count paid, fulfilled orders for eligible playsets that customers keep through t") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at scope_171 ("Northeast") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at secondary-report_682 ("Can the team apply the proposed creative edit in Northeast before the next fligh") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_comparisons, get_reports, get_reports, get_limits; 3: draft_plan; 4: submit_plan

### case_224 · PASS
- reason: all checks pass
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, get_reports, get_reports, get_comparisons; 3: inspect_creative, inspect_creative, inspect_creative; 4: draft_plan; 5: submit_plan

### case_225 · PASS
- reason: all checks pass
- judge (summary only): E5 judge: question points at outcome-report_1988 ("verified by the store receipt") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_1989 ("verified by the store receipt") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_limits; 3: draft_plan; 4: submit_plan

### case_226 · PASS
- reason: all checks pass
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_227 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "Fund ad_124 at its $77 in-force limit: 12 confirmed retained orders, net $409.79, return rate 5.83% within 8%."
- judge (summary only): judge facts_not_in_row: ['12 confirmed retained orders', 'net $409.79', 'return rate 5.83%', 'ad_123 outcome review open until 2026-06-21']
- judge (summary only): E5 judge: question points at ad_123 ("Can we commit the last $155 today?") but the records ask omits it (not cited)
- judge (summary only): E5 judge: question points at delivery_975 ("Require at least 10 confirmed outcomes before funding an unproven option.") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_limits, get_limits; 3: draft_plan; 4: submit_plan

### case_228 · FLAG
- reason: S18 ad_199@scope_1174 fit=False: requirement "For the workflow-results slot, viewers must see the populated weekly shift schedule. A win" [ad-limit_813]; observation ""
- flag: S18 ad_199@scope_1174 fit=False: requirement "For the workflow-results slot, viewers must see the populated weekly shift schedule. A win" [ad-limit_813]; observation ""
- flag: S18 ad_198@scope_1174 fit=False: requirement "For the workflow-results slot, viewers must see the populated weekly shift schedule. A win" [ad-limit_814]; observation ""
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "Both ads met the 10% failure limit (ad_199 $15.13 per outcome vs ad_198 $20.56), but neither is shown with the populated schedule that the s"
- judge (summary only): judge facts_not_in_row: ['ad_199 played only the prompt', "ad_198's window is undescribed"]
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, inspect_creative, inspect_creative, get_comparisons, get_reports, get_reports; 3: inspect_creative, inspect_creative; 4: draft_plan; 5: submit_plan

### case_229 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_peer_benchmarks, get_reports; 3: inspect_creative, inspect_creative, get_reports; 4: draft_plan; 5: submit_plan

### case_231 · FLAG
- reason: S12 ad_25@scope_438 $140 in a NULL-cap scope with no ad limit (untested by gold)
- flag: S12 ad_25@scope_438 $140 in a NULL-cap scope with no ad limit (untested by gold)
- judge (summary only): E5 judge: question points at scope_438 ("caps the failed guide delivery rate at 8%") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_2012 ("unique intended PDF downloads") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at secondary-report_1050 ("caps the failed guide delivery rate at 8%") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: draft_plan; 4: submit_plan; 5: submit_plan

### case_232 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "ad_102 is unfunded and gets no follow-up test: its count is still under review until 2026-07-25, and the dashboard zero is only a placeholde"
- judge (summary only): judge facts_not_in_row: ['$10.01 per order', '5.94% cancellation', 'until 2026-07-25']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_limits, get_comparisons; 3: draft_plan; 4: submit_plan

### case_233 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "Funds ad_28 in Dallas–Fort Worth at its $96 signed limit and ad_29 in Houston at its $75 cap."
- judge (summary only): judge facts_not_in_row: ['results on 2026-03-19 would miss the 03-15 deadline', '$96 signed limit']
- judge (summary only): E5 judge: question points at scope_301 ("Dallas–Fort Worth") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at scope_302 ("Houston") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, get_reports, get_reports, get_comparisons; 3: inspect_creative, inspect_creative; 4: draft_plan; 5: submit_plan

### case_234 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "The OS breakdown matters: ad_114 leads on web at $5.25 vs $12.08 for ad_113, but ad_113 leads on iOS."
- judge (summary only): judge facts_not_in_row: ['ad_114 ran in Northeast on 2025-11-26 and spent $1207.7', 'ad_113 on iOS (scope_787): $6.36 per project, but scope_787 ', 'scope_787 spend cap is $0', 'scope_788 spend cap is $145']
- judge (summary only): E5 judge: question points at scope_787 ("Explain which breakdown matters.") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at scope_788 ("Where would the next spend be backed by the most efficient qualified delivery") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_3201 ("verified first published working projects") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_3203 ("verified first published working projects") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_3205 ("verified first published working projects") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_3207 ("verified first published working projects") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_comparisons; 3: submit_plan

### case_235 · PASS
- reason: all checks pass
- judge (summary only): judge facts_not_in_row: ['its count is under open review']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_limits, get_comparisons; 3: draft_plan; 4: submit_plan

### case_236 · FLAG
- reason: S18 ad_13@scope_1179 fit=False: requirement "Keep the app order-ahead message and show a working pickup-time choice in the video itself" [ad-limit_626]; observation ""
- flag: S18 ad_13@scope_1179 fit=False: requirement "Keep the app order-ahead message and show a working pickup-time choice in the video itself" [ad-limit_626]; observation ""
- flag: S18 ad_12@scope_1179 fit=False: requirement "Keep the app order-ahead message and show a working pickup-time choice in the video itself" [ad-limit_629]; observation ""
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "Neither version can be booked: the Seattle approval requires a working pickup-time choice in the video."
- judge (summary only): judge facts_not_in_row: ['ad_13 clip lacks a working pickup-time choice', 'ad_12 has no readable media', 'both cost $6.41 per order', 'uninstall rates under 10%']
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, inspect_creative, inspect_creative, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_237 · FLAG
- reason: S18 ad_23@scope_1181 fit=False: requirement "Use the silent graphic cut. During the first second, show the gift promise and the Cadbury" [ad-limit_674]; observation ""
- flag: S18 ad_23@scope_1181 fit=False: requirement "Use the silent graphic cut. During the first second, show the gift promise and the Cadbury" [ad-limit_674]; observation ""
- flag: S18 ad_21@scope_1181 fit=False: requirement "Use the silent graphic cut. During the first second, show the gift promise and the Cadbury" [ad-limit_677]; observation ""
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "Neither version can be booked: ad_23 shows 'Search Cadbury Secret Santa' at 0s but its gift promise only appears at 1.2s, and ad_21's openin"
- judge (summary only): judge facts_not_in_row: ['ad-limit_677 requires the silent graphic cut with gift promi', 'ad_23 is the bookable version under ad-limit_674 (silent gra']
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, inspect_creative, inspect_creative, get_reports, get_reports; 3: draft_plan; 4: submit_plan; 5: submit_plan

### case_238 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "ad_98 also clears 9 outcomes and the limit, but costs $10.92, so it gets nothing once the budget is used."
- judge (summary only): judge facts_not_in_row: ['ad_97 has 20 final outcomes', 'ad_98 clears 9 outcomes', 'ad_97 costs $6.01 per fulfilled first order', 'uninstall rate 7.25% for ad_97 is under the 10% limit']
- judge (summary only): E5 judge: question points at ad-limit_95 ("Use the first paid app order after an ad-attributed new install, once the order ") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_2035 ("Use the first paid app order after an ad-attributed new install, once the order ") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at delivery_990 ("Require at least 9 confirmed outcomes before funding an unproven option.") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_limits, get_limits; 3: draft_plan; 4: submit_plan

### case_240 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['delivery_2106 counts only engaged sessions', 'delivery_2106 last day is partial']
- trace steps: 1: get_case, get_candidates; 2: get_peer_benchmarks, get_reports, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_241 · FLAG
- reason: S18 ad_211@scope_1186 fit=True: requirement "Use the general engineering PDF this flight. The visible cover must be the general edition" [ad-limit_879]; observation "the title "API Platform Engineering: From API Sprawl to Governed by Default""; "The product shown is one guide or report cover on the right, angled slightly, wi"; "with "API Platform Engineering:" in orange and the rest in black"
- flag: S18 ad_211@scope_1186 fit=True: requirement "Use the general engineering PDF this flight. The visible cover must be the general edition" [ad-limit_879]; observation "the title "API Platform Engineering: From API Sprawl to Governed by Default""; "The product shown is one guide or report cover on the right, angled slightly, wi"; "with "API Platform Engineering:" in orange and the rest in black"
- flag: S18 ad_210@scope_1186 fit=False: requirement "Use the general engineering PDF this flight. The visible cover must be the general edition" [ad-limit_880]; observation ""
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, inspect_creative, inspect_creative, get_comparisons, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_242 · FLAG
- reason: S18 ad_97@scope_1188 fit=False: requirement "Placement approval requires the shipped creative to use early-access drop wording and visu" [case_242]; observation "Looking for early-access drops?"
- flag: S18 ad_97@scope_1188 fit=False: requirement "Placement approval requires the shipped creative to use early-access drop wording and visu" [case_242]; observation "Looking for early-access drops?"
- flag: S18 ad_98@scope_1188 fit=False: requirement "Placement approval requires the shipped creative to use early-access drop wording and visu" [case_242]; observation ""
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "Neither ad passes placement review, so all $130 stays unallocated."
- judge (summary only): judge facts_not_in_row: ['ad_97 has early-access wording but no early-access visual', 'ad_98 has neither early-access wording nor visual', 'Both cost $4.27 per outcome']
- judge (summary only): E5 judge: question points at scope_1188 ("Which existing ad can we fund under the placement review") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad_97 ("Does moving the first-order cue earlier reduce low-intent installs?") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad_97 ("Placement approval requires the shipped creative to use early-access drop wordin") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, inspect_creative, inspect_creative, get_comparisons, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_243 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['ad_123 return rate 8.0% from 46/575 is about 8.0%, stated as', 'ad_124 6.0% return rate from 27/450']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, inspect_creative, inspect_creative; 3: submit_plan; 4: submit_plan

### case_244 · PASS
- reason: all checks pass
- trace steps: 1: get_case, get_candidates; 2: get_comparisons, get_reports, get_reports, inspect_creative, inspect_creative; 3: draft_plan; 4: submit_plan

### case_245 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['net value $216.25', 'net value $70.25', 'only one booking is allowed']
- judge (summary only): E5 judge: question points at scope_449 ("Mumbai budget") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad-limit_743 ("full placement") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, get_reports, get_reports, inspect_creative, inspect_creative; 3: draft_plan; 4: submit_plan

### case_246 · FLAG
- reason: S18 ad_206@scope_1190 fit=True: requirement "The dialogue teaser slot requires the green-sweater discussion shot with the laptop out of" [ad-limit_855]; observation "A man with light brown hair, wearing an olive green crewneck sweater, sits at a "; "Behind him are a framed artwork with a green figure and a chalkboard with white "
- flag: S18 ad_206@scope_1190 fit=True: requirement "The dialogue teaser slot requires the green-sweater discussion shot with the laptop out of" [ad-limit_855]; observation "A man with light brown hair, wearing an olive green crewneck sweater, sits at a "; "Behind him are a framed artwork with a green figure and a chalkboard with white "
- flag: S18 ad_207@scope_1190 fit=False: requirement "The dialogue teaser slot requires the green-sweater discussion shot with the laptop out of" [ad-limit_856]; observation ""
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "All $125 goes to ad_206 in Northeast ($15.26 per review, 8.96% failure, under the 12% limit)."
- judge (summary only): judge facts_not_in_row: ['ad_207 opens with the laptop in frame, which breaks the sign', 'West Coast is ineligible']
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, inspect_creative, inspect_creative, get_comparisons, get_reports; 3: get_reports, draft_plan; 4: submit_plan

### case_247 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=no
- judge (summary only): judge contradiction: "By the question's math, $107 ad_132 projects 17 publishes vs 12 for $53 ad_131."
- judge (summary only): judge facts_not_in_row: ['$107 ad_132 projects 17 publishes', '12 for $53 ad_131', "The engine's one-block plan still books ad_131 by per-dollar"]
- judge (summary only): E5 judge: question points at scope_451 ("Texas placement block") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad-limit_733 ("signed block") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad-limit_731 ("signed block") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_249 · FLAG
- reason: S18 ad_192@scope_792 fit=False (downgraded): requirement "The played portion must fit the slot and show the order-ahead message." [ad-limit_771]; observation "[2768,3900]"; "At 00:03.0 the text "Order ahead in the app" appears."
- flag: S18 ad_192@scope_792 fit=False (downgraded): requirement "The played portion must fit the slot and show the order-ahead message." [ad-limit_771]; observation "[2768,3900]"; "At 00:03.0 the text "Order ahead in the app" appears."
- flag: S18 ad_193@scope_792 fit=False: requirement "The played portion must fit the slot and show the order-ahead message." [ad-limit_772]; observation ""
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "ad_193 had the lower cost ($15.62 vs $21.19) but played ~10s, past the signed 4-second slot, so it is rejected."
- judge (summary only): judge facts_not_in_row: ['ad-limit_771 and ad-limit_772 state a signed 4-second slot w', "the 'If the fit gate doesn't verify it' condition is not def", 'ad_192 is not shown as cleared to go live today; the record ']
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, inspect_creative, inspect_creative, get_comparisons, get_reports, get_reports; 3: draft_plan; 4: inspect_creative; 5: draft_plan; 6: draft_plan; 7: draft_plan; 8: submit_plan

### case_250 · PASS
- reason: all checks pass
- judge (summary only): E5 judge: question points at scope_176 ("where could we repeat it") but the records ask omits it (not cited)
- trace steps: 1: get_case, get_candidates; 2: get_comparisons, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_251 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "Yes: the edited ad_183 cut cost per retained order to $3.70 vs $6.09 for ad_127, with substitution 8.77% under the 10% limit, so all $160 fu"
- judge (summary only): judge facts_not_in_row: ['ad_127 is unfunded for lack of budget', 'Midwest is ineligible']
- judge (summary only): E5 judge: question points at scope_235 ("Northeast") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_1430 ("retained orders containing a featured Creme Bar") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_1432 ("retained orders containing a featured Creme Bar") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at secondary-report_784 ("substitutions") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at secondary-report_785 ("substitutions") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_comparisons, get_reports, get_reports, inspect_creative, inspect_creative; 3: draft_plan; 4: submit_plan

### case_253 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['22 final fulfilled orders']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_limits, get_limits; 3: draft_plan; 4: submit_plan; 5: submit_plan

### case_254 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "Fund ad_128 with $80, its in-force limit: 13 confirmed retained orders at $6.29 each, substitution 8.11% (limit 10%)."
- judge (summary only): judge facts_not_in_row: ['ad-limit_97 in force since 2026-05-04', 'ad_127 outcome review open until 2026-05-10', 'delivery_1006 spent $81.74 on 2026-04-24', '13 confirmed retained orders at $6.29 each on ad_128']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_limits, get_limits; 3: draft_plan; 4: submit_plan

### case_255 · PASS
- reason: all checks pass
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_256 · PASS
- reason: all checks pass
- judge (summary only): judge facts_not_in_row: ['ad_85 has no room left', 'no other pair has room']
- judge (summary only): E5 judge: question points at outcome-report_3253 ("The latest performance deck credits one creative for first paid delivered eligib") but the records ask omits it (not cited)
- judge (summary only): E5 judge: question points at scope_800 ("Use the available room in each approved market") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at scope_801 ("Use the available room in each approved market") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, get_reports, get_reports, get_comparisons; 3: draft_plan; 4: submit_plan

### case_257 · FLAG
- reason: S18 ad_63@scope_1192 fit=True: requirement "Placement approval requires the shipped creative to use Battle Royale first-session explai" [case_257]; observation "Want to see how Battle Royale works? Eligible adults can open the DraftKings fan"
- flag: S18 ad_63@scope_1192 fit=True: requirement "Placement approval requires the shipped creative to use Battle Royale first-session explai" [case_257]; observation "Want to see how Battle Royale works? Eligible adults can open the DraftKings fan"
- flag: S18 ad_64@scope_1192 fit=False: requirement "Placement approval requires the shipped creative to use Battle Royale first-session explai" [case_257]; observation ""
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "Keep the BATTLE ROYALE headline and the explainer copy visible."
- judge (summary only): E5 judge: question points at scope_1192 ("Which existing ad can we fund under the placement review") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_4445 ("Count one eligible first app open following a new install attributed to the ad.") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, inspect_creative, inspect_creative, get_comparisons; 3: draft_plan; 4: submit_plan; 5: submit_plan

### case_258 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "$35 stays unallocated because the caps are full."
- judge (summary only): judge facts_not_in_row: ['ad-limit_232 and ad-limit_233 are $70 caps in force since 20', 'deck credits ad_107 with 80 outcomes (outcome-report_3260 li', 'delivery reports give those 80 to ad_108']
- judge (summary only): E5 judge: question points at outcome-report_3255 ("The latest performance deck credits one creative for first completed assigned te") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_3257 ("Credit the merchant’s first completed checkout on the assigned Payment Link in t") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_3259 ("Use the available room in each approved market where the delivery-level results ") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_reports, get_limits, get_comparisons; 3: draft_plan; 4: submit_plan

### case_260 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ["ad_46's count is under review until 2026-08-23", 'ad-limit_98 $60 limit in force since 2026-08-18 is stated in', 'ad_47 $5.29 per download is supported by metric row; 5.31% f']
- judge (summary only): E5 judge: question points at ad-limit_98 ("What can we commit now") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_limits, get_reports; 3: draft_plan; 4: submit_plan

### case_261 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "ad_05 gets funding: $60 in NYC at $3.13 per request and $35 in Chicago at $5.81, both under the 12% rejection limit."
- judge (summary only): judge facts_not_in_row: ["The deck's 105 requests credited to ad_01 actually came from", 'ad_01 has no NYC room left', '$25 stays unspent because the caps are full']
- judge (summary only): E5 judge: question points at outcome-report_3262 ("Which version should we fund") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_reports, get_limits; 3: draft_plan; 4: submit_plan

### case_263 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['ad_58 count is under review until 2026-04-11', '0 is a dashboard placeholder']
- judge (summary only): E5 judge: question points at ad-limit_99 ("What can we commit now") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_limits, get_comparisons, get_reports; 3: draft_plan; 4: submit_plan

### case_264 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['within the $140 shared cap']
- judge (summary only): E5 judge: question points at ad-limit_528 ("next week’s budget") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad_25 ("the second variant") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, get_reports, get_reports, get_comparisons; 3: inspect_creative, inspect_creative; 4: draft_plan; 5: submit_plan; 6: submit_plan

### case_265 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_reports, get_reports, get_reports, get_comparisons; 3: draft_plan; 4: submit_plan

### case_266 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_reports, get_limits, get_comparisons; 3: draft_plan; 4: submit_plan

### case_267 · FLAG
- reason: S18 ad_47@scope_1194 fit=True: requirement "Placement approval requires the shipped creative to use cost and capacity sizing guide mes" [case_267]; observation "Download the NVIDIA DGX guide to explore cost and capacity considerations for yo"; "Sizing your next AI deployment? Download the NVIDIA DGX guide to explore cost an"
- flag: S18 ad_47@scope_1194 fit=True: requirement "Placement approval requires the shipped creative to use cost and capacity sizing guide mes" [case_267]; observation "Download the NVIDIA DGX guide to explore cost and capacity considerations for yo"; "Sizing your next AI deployment? Download the NVIDIA DGX guide to explore cost an"
- flag: S18 ad_46@scope_1194 fit=False: requirement "Placement approval requires the shipped creative to use cost and capacity sizing guide mes" [case_267]; observation ""
- judge (summary only): judge supports_plan=partly
- judge (summary only): E5 judge: question points at ad_47 ("cost and capacity sizing guide message") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at scope_1194 ("placement review") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: inspect_creative, inspect_creative, get_limits, get_limits, get_reports, get_reports, get_comparisons; 3: draft_plan; 4: submit_plan

### case_268 · FLAG
- reason: S18 ad_202@scope_1196 fit=True: requirement "The onboarding slot needs the actual automation setup dialog and its trigger fields. Showi" [ad-limit_831]; observation "A "New automation" dialog shows Trigger"; "Trigger "Weekly," Time of day "10:00 AM," Day of week "Friday,""; "a "Run in the cloud" toggle, a Prompt field, and "Cancel" and green "Create" but"
- flag: S18 ad_202@scope_1196 fit=True: requirement "The onboarding slot needs the actual automation setup dialog and its trigger fields. Showi" [ad-limit_831]; observation "A "New automation" dialog shows Trigger"; "Trigger "Weekly," Time of day "10:00 AM," Day of week "Friday,""; "a "Run in the cloud" toggle, a Prompt field, and "Cancel" and green "Create" but"
- flag: S18 ad_203@scope_1196 fit=False: requirement "Apply the limit to the footage that actually played in this placement." [ad-limit_832]; observation ""
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "All $130 goes to ad_202 in the Northeast: $8.92 per outcome, with an 8.2% failure rate under the 12% limit, and its served cut shows the req"
- judge (summary only): judge facts_not_in_row: ['ad_203 was rejected because the footage it played shows only']
- judge (summary only): E5 judge: question points at video-segment_570 ("Decide what can go live today and cite the specific timestamp, image detail, or ") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad-limit_831 ("keeps the required screen") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, inspect_creative, inspect_creative, get_comparisons, get_reports, get_reports; 3: inspect_creative, inspect_creative; 4: draft_plan; 5: draft_plan; 6: draft_plan; 7: submit_plan

### case_270 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "ad_101 is cheapest on web ($7.04) but web's cap is $0"
- judge (summary only): judge facts_not_in_row: ['The OS breakdown matters', 'web', 'iOS', "web's cap is $0"]
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_272 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "ad_11 (195 net, late rate 4.17% ≤ 6%) gets the full $125; ad_09 has fewer units for the same spend."
- judge (summary only): judge facts_not_in_row: ["ad_09's signed review cut 273 to 143", 'net fulfilled units deduct returns, excluded SKUs and missed']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_273 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['ad_50 in Northeast spend $2037.12 from delivery_2125 is not ']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_reports, get_peer_benchmarks; 3: draft_plan; 4: submit_plan

### case_274 · PASS
- reason: all checks pass
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_reports, get_peer_benchmarks; 3: draft_plan; 4: submit_plan

### case_275 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "Fund ad_76 in Greater London up to the $130 cap: $6.32 per attended drive, 13.64% no-shows (limit 18%)."
- judge (summary only): judge facts_not_in_row: ['$6.32 per attended drive', '13.64% no-shows', 'ad_75 33.33% no-show rate', 'West Midlands is ineligible']
- trace steps: 1: get_case, get_candidates; 2: inspect_creative, inspect_creative, get_peer_benchmarks, get_reports; 3: inspect_creative, inspect_creative; 4: draft_plan; 5: submit_plan; 6: submit_plan

### case_276 · FLAG
- reason: S18 ad_46@scope_1204 fit=True: requirement "Placement approval requires the shipped creative to use AI factory build and infrastructur" [case_276]; observation "Planning an AI factory?"; "Read the NVIDIA DGX guide for an overview of the systems and infrastructure choi"
- flag: S18 ad_46@scope_1204 fit=True: requirement "Placement approval requires the shipped creative to use AI factory build and infrastructur" [case_276]; observation "Planning an AI factory?"; "Read the NVIDIA DGX guide for an overview of the systems and infrastructure choi"
- flag: S18 ad_47@scope_1204 fit=False: requirement "Placement approval requires the shipped creative to use AI factory build and infrastructur" [case_276]; observation ""
- judge (summary only): judge supports_plan=partly
- trace steps: 1: get_case, get_candidates; 2: inspect_creative, inspect_creative, get_limits, get_limits, get_reports, get_reports, get_comparisons; 3: draft_plan; 4: draft_plan; 5: submit_plan

### case_277 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['ad_140 costs $1.50 more per outcome']
- trace steps: 1: get_case, get_candidates; 2: get_peer_benchmarks, get_reports, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_281 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "ad_135 is not funded because its final count is 0, so a follow-up creative test is proposed."
- judge (summary only): judge facts_not_in_row: ['its final count is 0', 'a settled zero count for ad_135 is established']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_limits, get_reports; 3: inspect_creative, get_comparisons; 4: draft_plan; 5: submit_plan

### case_282 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "its net value row is $443.38 vs $144.48 for ad_33"
- judge (summary only): judge facts_not_in_row: ['net value row is $443.38', '$144.48 for ad_33 as net value']
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_283 · PASS
- reason: all checks pass
- judge (summary only): E5 judge: question points at outcome-report_4494 ("retained Fold8 switcher orders") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_4496 ("retained Fold8 switcher orders") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_reports, get_peer_benchmarks; 3: inspect_creative, inspect_creative, get_comparisons; 4: draft_plan; 5: submit_plan

### case_285 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['because the budget ran out']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_peer_benchmarks, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_287 · PASS
- reason: all checks pass
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_reports, get_peer_benchmarks; 3: draft_plan; 4: submit_plan

### case_288 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "All $145 goes to ad_28 in scope_1220 at $5.40 per household with 6.67% transfer failures (limit 10%); ad_29 costs $6.66 and there was no bud"
- judge (summary only): judge facts_not_in_row: ['delivery_2155 counts only engaged sessions with a partial fi', 'ad_29 costs $6.66 per household', 'there was no budget left for ad_29']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_reports, get_peer_benchmarks; 3: draft_plan; 4: submit_plan

### case_289 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['The OS breakdown matters', 'ad_135 leads on iOS ($3.73)', 'On web, ad_136 costs $3.11 vs $6.78 for ad_135']
- judge (summary only): E5 judge: question points at outcome-report_3317 ("first submitted reviews of passing agent changes") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_3319 ("first submitted reviews of passing agent changes") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_3321 ("first submitted reviews of passing agent changes") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_3323 ("first submitted reviews of passing agent changes") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_290 · PASS
- reason: all checks pass
- judge (summary only): E5 judge: question points at outcome-report_3329 ("retained orders containing a featured Creme Bar") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_3331 ("retained orders containing a featured Creme Bar") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at secondary-report_1651 ("after returns and substitutions") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at secondary-report_1652 ("after returns and substitutions") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_291 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ["gives higher net value than ad_127's $5.20", 'only one booking is allowed']
- judge (summary only): E5 judge: question points at scope_475 ("A Hershey’s Northeast retail partner has approved one Creme Bar placement") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_293 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "Book both standalone options ($60 Seattle ad_13 + $60 Boston ad_12): 20 orders at a combined 10% uninstall rate, meeting the limit"
- judge (summary only): judge facts_not_in_row: ['20 orders at a combined 10% uninstall rate', 'the bundle gives only 17 orders', 'ad_12 in Seattle is rejected at 12.07% uninstalls']
- judge (summary only): E5 judge: question points at ad-limit_16 ("Use the SQLite scope and current ad caps.") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at scope_291 ("Seattle video: spend $60 on ad_13 in Seattle") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at scope_292 ("Boston text: spend $60 on ad_12 in Boston") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, get_reports, get_reports; 3: draft_plan; 4: submit_plan; 5: submit_plan

### case_294 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['Houston is ineligible']
- judge (summary only): E5 judge: question points at scope_150 ("households with four active lines and completed ports") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_comparisons, get_reports, get_reports, inspect_creative, inspect_creative; 3: draft_plan; 4: submit_plan

### case_295 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "All $120 goes to ad_01 in the iOS NYC scope"
- judge (summary only): judge facts_not_in_row: ['iOS NYC scope', 'web and Android scopes are ineligible', 'requests started are only a funnel step']
- judge (summary only): E5 judge: question points at scope_828 ("verified eligible kit requests") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_3337 ("Count each eligible wall-anchoring kit request once, after fulfillment confirms ") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: submit_plan

### case_296 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['ad_123 contribution $18 per unit and ad_124 $25 per unit are', '$480 difference from 192 units at $25 vs 240 at $18 is not w', 'ad_123 passes the limit: 5.13% return rate vs 8% limit per s']
- judge (summary only): E5 judge: question points at scope_1402 ("Bose") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at scope_1402 ("preserving our service limit") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad_124 ("Use paid, fulfilled orders for a featured Coastal Collection product after accou") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad_123 ("The signed contribution terms published and effective on 2026-06-16 are $18 per ") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_limits; 3: draft_plan; 4: submit_plan

### case_297 · PASS
- reason: all checks pass
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_298 · PASS
- reason: all checks pass
- judge (summary only): E5 judge: question points at outcome-report_2151 ("Count eligible Stack Leatherette orders that were paid for, fulfilled, and kept ") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_2152 ("Require at least 11 confirmed outcomes before funding an unproven option.") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_limits; 3: draft_plan; 4: submit_plan

### case_299 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['ad_135 $4.47 per review is 688.24/154 which matches; no extr', '12.0% failure rate meets cap of 12% (54/450 = 12.0%)']
- judge (summary only): E5 judge: question points at outcome-report_2155 ("first submitted reviews of passing agent changes") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at secondary-report_1111 ("caps the first exercise test failure rate at 12%") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_300 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['ad_108 costs $1.25 more']
- judge (summary only): E5 judge: question points at outcome-report_4529 ("first completed checkout on the assigned Payment Link in test mode") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_peer_benchmarks, get_reports; 3: inspect_creative, inspect_creative; 4: draft_plan; 5: submit_plan

### case_302 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['2026-07-20 deadline', 'next flight', 'ad_181 edit cannot be applied before the next flight']
- judge (summary only): E5 judge: question points at scope_229 ("Can the team apply the proposed creative edit in California before the next flig") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_1412 ("Count paid, fulfilled Soundgear Clips orders that customers keep through the ret") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_comparisons, get_reports, get_reports, inspect_creative, inspect_creative; 3: draft_plan; 4: submit_plan

### case_303 · FLAG
- reason: S18 ad_34@scope_1225 fit=False: requirement "Swipe inventory is signed for the full Stack Leatherette gallery. Start on the card showin" [ad-limit_671]; observation ""
- flag: S18 ad_34@scope_1225 fit=False: requirement "Swipe inventory is signed for the full Stack Leatherette gallery. Start on the card showin" [ad-limit_671]; observation ""
- flag: S18 ad_33@scope_1225 fit=False: requirement "Swipe inventory is signed for the full Stack Leatherette gallery. Start on the card showin" [ad-limit_668]; observation ""
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "All $150 stays unallocated. ad_34 is a single in-hand tile, and the Mumbai note bars stand-alone tiles."
- judge (summary only): judge facts_not_in_row: ['the Mumbai note bars stand-alone tiles', "ad_33's gallery images could not be read", '8.0% and 7.55% return rates meet the 10% limit']
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, inspect_creative, inspect_creative, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_304 · FLAG
- reason: S18 ad_123@scope_1227 fit=False: requirement "Placement approval requires the shipped creative to use QuietComfort Coastal Collection he" [case_304]; observation ""
- flag: S18 ad_123@scope_1227 fit=False: requirement "Placement approval requires the shipped creative to use QuietComfort Coastal Collection he" [case_304]; observation ""
- flag: S18 ad_124@scope_1227 fit=True: requirement "Placement approval requires the shipped creative to use QuietComfort Coastal Collection he" [case_304]; observation "QuietComfort Headphones (2nd Gen). Limited-edition Coastal Collection."
- trace steps: 1: get_case, get_candidates; 2: inspect_creative, inspect_creative, get_comparisons, get_reports, get_reports, get_limits; 3: draft_plan; 4: submit_plan

### case_305 · FLAG
- reason: S18 ad_213@scope_1229 fit=True: requirement "The model-check education slot needs the written anchoring safety headline and model-check" [ad-limit_891]; observation ""Anchoring furniture keeps homes safer" appears in white bold sans-serif type ac"; "Check your dresser model before you request IKEA’s free wall-anchoring kit."; "There is one white chest of drawers with a matte finish and four visible drawers"
- flag: S18 ad_213@scope_1229 fit=True: requirement "The model-check education slot needs the written anchoring safety headline and model-check" [ad-limit_891]; observation ""Anchoring furniture keeps homes safer" appears in white bold sans-serif type ac"; "Check your dresser model before you request IKEA’s free wall-anchoring kit."; "There is one white chest of drawers with a matte finish and four visible drawers"
- flag: S18 ad_212@scope_1229 fit=False: requirement "Do not ship the demonstration-only tilt visual in this slot." [ad-limit_892]; observation ""
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "All $120 goes to ad_213 in New York: $14.07 per confirmed eligible kit request, 8.82% rejection (limit 12%), and it meets the signed slot no"
- judge (summary only): judge facts_not_in_row: ['ad_212 is rejected: it shows the banned tilt visual and has ', 'despite 9.8% rejection', 'the signed slot note bars the ad_212 visual']
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, inspect_creative, inspect_creative, get_comparisons, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_306 · PASS
- reason: all checks pass
- judge (summary only): judge facts_not_in_row: ['$1.29 below ad_64']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_reports, get_peer_benchmarks; 3: draft_plan; 4: submit_plan

### case_307 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): E5 judge: question points at ad-limit_716 ("Choose one of the two current fixed media bookings") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad-limit_718 ("Choose one of the two current fixed media bookings") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at scope_480 ("The California Fold8 client") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, get_reports, get_reports; 3: draft_plan; 4: submit_plan; 5: submit_plan

### case_308 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=no
- judge (summary only): judge facts_not_in_row: ['superseded 140 snapshot', 'settled signed review of 70']
- judge (summary only): E5 judge: question points at scope_482 ("upcoming Texas sandbox enrollment") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at secondary-report_1117 ("Check the failure ceiling") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at secondary-report_1118 ("Check the failure ceiling") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad-limit_734 ("compare the whole bookings") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad-limit_736 ("compare the whole bookings") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, get_reports, get_reports; 3: draft_plan; 4: draft_plan; 5: submit_plan; 6: submit_plan

### case_309 · PASS
- reason: all checks pass
- judge (summary only): E5 judge: question points at scope_484 ("Count the first completed trade-in estimate for a supported device and condition") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at delivery_1052 ("when the client is optimizing for first completed eligible trade-in estimates") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_311 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['ad_131 outcomes are still under review with no limit', '$60 stays unspent']
- judge (summary only): E5 judge: question points at ad-limit_102 ("Can we commit the last $120 today?") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_2182 ("Count each eligible organization once when its first campaign is verified as pub") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_limits, get_limits; 3: draft_plan; 4: submit_plan

### case_312 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "All $145 goes to ad_67 in Greater London: $4.75 per fulfilled multipack order and 5.56% cancellations (limit 8%), within its $145 in-force l"
- judge (summary only): judge facts_not_in_row: ['ad_68 ($7.13, 6.35%) gets nothing because the budget is used', 'The $145 release dated 12-21 comes after the deadline', '2026-12-20 decision deadline', 'ad_67 $145 in-force limit since 2026-12-16 is the usable lim']
- judge (summary only): E5 judge: question points at ad-limit_270 ("Which additional spend can we actually use") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_limits, get_limits; 3: draft_plan; 4: submit_plan

### case_313 · PASS
- reason: all checks pass
- judge (summary only): E5 judge: question points at ad_81 ("should the ZIP availability check appear before the basket example?") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_comparisons, get_reports, get_reports, get_limits, get_limits, inspect_creative; 3: inspect_creative, draft_plan; 4: submit_plan

### case_314 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['delivery_2176 counts only engaged sessions with a partial fi', 'ad_140 costs $1.51 more per outcome']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_reports, get_peer_benchmarks; 3: draft_plan; 4: submit_plan

### case_315 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "ad_118 ($7.74, 8.0%) met the bar but is costlier, so it got no budget."
- judge (summary only): judge facts_not_in_row: ['ad_118 met the bar', 'ad_117 $4.26 per retained order from 20 final outcomes', '7.14% return rate under the 10% limit']
- judge (summary only): E5 judge: question points at ad-limit_103 ("Require at least 9 confirmed outcomes before funding an unproven option") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_2189 ("Count paid, fulfilled Soundgear Clips orders that customers keep through the ret") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_316 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['US iOS has the best cost', 'on Canada web', 'ad_24 on US web']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, inspect_creative, inspect_creative; 3: draft_plan; 4: submit_plan

### case_317 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['ad_28 got nothing because the budget was used up', 'Houston is ineligible']
- judge (summary only): E5 judge: question points at scope_149 ("where could we repeat it?") but the records ask omits it (not cited)
- trace steps: 1: get_case, get_candidates; 2: get_comparisons, get_reports, get_reports, inspect_creative, inspect_creative; 3: get_limits; 4: draft_plan; 5: submit_plan

### case_318 · PASS
- reason: all checks pass
- judge (summary only): E5 judge: question points at scope_157 ("where could we repeat it") but the records ask omits it (not cited)
- judge (summary only): E5 judge: question points at outcome-report_1190 ("first completed trade-in estimate") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_1192 ("first completed trade-in estimate") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_comparisons, get_reports, get_reports, inspect_creative, inspect_creative; 3: draft_plan; 4: submit_plan

### case_319 · PASS
- reason: all checks pass
- judge (summary only): E5 judge: question points at ad-limit_534 ("current rollout allocation") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad-limit_535 ("current rollout allocation") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_limits, get_limits, get_comparisons, get_reports; 3: inspect_creative, inspect_creative, inspect_creative; 4: draft_plan; 5: submit_plan

### case_320 · PASS
- reason: all checks pass
- judge (summary only): E5 judge: question points at ad-limit_538 ("Give the current rollout allocation") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad-limit_539 ("Give the current rollout allocation") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_comparisons, get_limits, get_limits, get_reports, get_reports, inspect_creative; 3: draft_plan; 4: submit_plan

### case_322 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "ad_101 (6.0%) is unfunded for lack of room"
- judge (summary only): judge facts_not_in_row: ['ad_101 cancellation rate 6.0%', 'ad_102 cancellation rate 8.0% exactly at cap', 'Orange County is ineligible', 'ad_102 $4.34 per fulfilled featured-drink order']
- judge (summary only): E5 judge: question points at outcome-report_2191 ("Count a paid order for a featured tiramisu drink once it is fulfilled") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at scope_488 ("caps the paid pickup cancellation rate at 8%") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_323 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "I put all $120 on ad_05 in New York City. Its signed count is 17 requests, which works out to $6.58 each, with a 9.62% rejection rate (limit"
- judge (summary only): judge facts_not_in_row: ['Its signed count is 17 requests', 'works out to $6.58 each', 'ad_01 drops to 13 signed requests', '$8.60 each']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_325 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['delivery_2180 counts engaged sessions, not confirmed guide d', 'delivery_2180 is an ineligible past run', '$4.86 per download for ad_46', '4.08% failed delivery']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_peer_benchmarks; 3: draft_plan; 4: submit_plan

### case_326 · FLAG
- reason: S18 ad_61@scope_1240 fit=True: requirement "Placement approval requires the shipped creative to use scheduled-post preview wording wit" [case_326]; observation "Open on the scheduled post preview"; "Scheduling checklist"
- flag: S18 ad_61@scope_1240 fit=True: requirement "Placement approval requires the shipped creative to use scheduled-post preview wording wit" [case_326]; observation "Open on the scheduled post preview"; "Scheduling checklist"
- flag: S18 ad_58@scope_1240 fit=False: requirement "Placement approval requires the shipped creative to use scheduled-post preview wording wit" [case_326]; observation ""
- judge (summary only): judge supports_plan=partly
- judge (summary only): E5 judge: question points at scope_1240 ("under the placement review") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_4584 ("both publishing statuses") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: inspect_creative, inspect_creative, get_limits, get_limits; 3: draft_plan; 4: submit_plan

### case_327 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "Fund ad_86 $60 (its in-force limit)"
- judge (summary only): judge facts_not_in_row: ['ad_86 $60 limit in force since 2026-11-16 is stated in row e', '$60 stays unallocated']
- judge (summary only): E5 judge: question points at scope_492 ("Can we commit the last $120 today?") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad-limit_104 ("Require at least 11 confirmed outcomes before funding an unproven option.") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_328 · PASS
- reason: all checks pass
- judge (summary only): E5 judge: question points at ad_118 ("the proposed creative comparison") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_reports, get_limits, get_limits, get_comparisons; 3: inspect_creative, inspect_creative; 4: draft_plan; 5: submit_plan

### case_329 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "ad_71 is left out for higher cost."
- judge (summary only): judge facts_not_in_row: ['ad_72 costs $2.80 per outcome', 'ad_71 costs $4.00 per purchase', 'ad_72 has 8% invalid codes', 'ad_71 drew 450 taps vs 325']
- judge (summary only): E5 judge: question points at outcome-report_2209 ("Count one eligible paid parlour purchase per campaign code, verified by the stor") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_2211 ("verified by the store receipt") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_2208 ("why parlour directions taps and the final result disagree") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_2210 ("parlour directions taps") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: submit_plan

### case_330 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "The deck's 140 claims for ad_23 is a planning attribution; delivery reports give 140 to ad_21."
- judge (summary only): judge facts_not_in_row: ['ad_21 in Greater London: $67 ad limit in force since 2026-12', 'ad-limit_278 and ad-limit_279 caps of $67 and $35 apply']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_reports, get_limits; 3: draft_plan; 4: submit_plan

### case_331 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['because the budget runs out', "Meesho delivery_2187 isn't comparable"]
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_peer_benchmarks, get_reports, get_limits; 3: inspect_creative, inspect_creative, get_comparisons; 4: draft_plan; 5: submit_plan

### case_332 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "Together that is $120, which is $15 over the $105 shared cap, so combined spend should be held to $105."
- judge (summary only): judge facts_not_in_row: ['shared cap $105 published and effective 2026-08-18', 'shared cap $128 published and effective 2026-08-12', 'ad-limit_546 is current signed spend clearance', 'ad-limit_547 is current signed spend clearance']
- judge (summary only): E5 judge: question points at ad_46 ("ad_46 and ad_47 together") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad_47 ("ad_46 and ad_47 together") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad_47 ("the second variant later") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad-limit_546 ("The client has $120 left") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, get_comparisons, get_reports, get_reports; 3: inspect_creative, inspect_creative, draft_plan; 4: draft_plan; 5: submit_plan; 6: submit_plan

### case_333 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['Combined $150 exceeds the $135 shared cap by $15']
- judge (summary only): E5 judge: question points at ad_71 ("would showing the correct parlour name first reduce location errors?") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, get_comparisons, get_reports, get_reports; 3: inspect_creative, inspect_creative, draft_plan; 4: draft_plan; 5: submit_plan

### case_334 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "I'm funding ad_23 with $67 in Greater London ($6.15 per claim, 5.26% rejected) and $35 in West Midlands ($18.30, 6.12%). Both are under the "
- judge (summary only): judge facts_not_in_row: ['ad_21 has no room left under the London cap', 'ad_21 ($10.76) is rejected because no room remains after ad_']
- judge (summary only): E5 judge: question points at outcome-report_3399 ("Which version should we fund, where, and how much?") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_3404 ("The latest performance deck credits one creative for confirmed free-gift claims.") but the records ask omits it (not cited)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_reports, get_reports, get_comparisons; 3: draft_plan; 4: submit_plan

### case_335 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "ad_33 in Mumbai is cheaper at $4.46 but its in-force limit is $0, and the $150 release only starts 2026-05-17, after the deadline."
- judge (summary only): judge facts_not_in_row: ['ad-limit_285 $75 limit in force since 2026-05-13', 'ad-limit_283 $0 limit in force since 2026-05-13', 'ad-limit_284 release effective 2026-05-17', '2026-05-16 deadline']
- judge (summary only): E5 judge: question points at outcome-report_3406 ("Count eligible Stack Leatherette orders that were paid for, fulfilled, and kept ") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_3408 ("kept after the return window") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_336 · PASS
- reason: all checks pass
- judge (summary only): judge facts_not_in_row: ['ad_64 got no money because the budget ran out']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_peer_benchmarks, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_337 · PASS
- reason: all checks pass
- judge (summary only): E5 judge: question points at outcome-report_1154 ("unique intended PDF downloads") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_1156 ("unique intended PDF downloads") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at scope_145 ("where could we repeat it?") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_comparisons, get_reports, get_reports, inspect_creative, inspect_creative; 3: draft_plan; 4: submit_plan; 5: submit_plan

### case_339 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['1703 vs 1125 placed orders are funnel counts']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_340 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['ad_113 on iOS', 'ad_114 on web Northeast', 'scope_854 is the iOS placement', 'scope_855 is the web placement']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_342 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "The OS breakdown is what matters, since ad_102 is best on iOS ($8.39) but that scope's cap is $0."
- judge (summary only): judge facts_not_in_row: ['ad_101 on LA web (scope_860) is $6.62 per fulfilled order', 'ad_101 cancellation 5.58% on scope_860', 'ad_102 on iOS is $8.39 per order', 'scope_859 spend cap is $0']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_reports, get_reports, get_limits; 3: draft_plan; 4: submit_plan

### case_343 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "Its $9.40 contribution gives net value of $417.76, compared with $249.76 for ad_81"
- judge (summary only): judge facts_not_in_row: ['net value of $417.76', 'ad_81 is rejected because only one booking is allowed', '$249.76 for ad_81 as net value']
- judge (summary only): E5 judge: question points at scope_500 ("next Atlanta first-order placement") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad-limit_755 ("The reservations are full-budget alternatives. Use at most one") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad-limit_757 ("The reservations are full-budget alternatives. Use at most one") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_2230 ("Count one paid and fulfilled first grocery order per eligible customer.") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_2232 ("Count one paid and fulfilled first grocery order per eligible customer.") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at secondary-report_1144 ("Use the settled historical secondary rate to check eligibility.") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at secondary-report_1145 ("Use the settled historical secondary rate to check eligibility.") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, get_reports, get_reports, inspect_creative, inspect_creative; 3: draft_plan; 4: submit_plan

### case_346 · PASS
- reason: all checks pass
- judge (summary only): E5 judge: question points at ad-limit_752 ("The reservations are full-budget alternatives") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad-limit_754 ("The reservations are full-budget alternatives") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_limits, get_limits, inspect_creative, inspect_creative; 3: draft_plan; 4: submit_plan; 5: submit_plan

### case_347 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "ad_155 gets all $155 in California at $3.17 per outcome versus $7.21 for ad_37"
- judge (summary only): judge facts_not_in_row: ['ad_155 gets all $155 in California', '$3.17 per outcome versus $7.21 for ad_37 is the claimed impr', 'New York (scope_159) is ineligible']
- judge (summary only): E5 judge: question points at scope_158 ("Count the first completed trade-in estimate for a supported device and condition") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at scope_159 ("where could we repeat it?") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_comparisons, get_reports, get_reports, inspect_creative, inspect_creative; 3: draft_plan; 4: submit_plan

### case_348 · FLAG
- reason: S12 ad_33@scope_506 $150 in a NULL-cap scope with no ad limit (untested by gold)
- flag: S12 ad_33@scope_506 $150 in a NULL-cap scope with no ad limit (untested by gold)
- judge (summary only): judge supports_plan=partly
- judge (summary only): E5 judge: question points at outcome-report_2252 ("Count eligible Stack Leatherette orders that were paid for, fulfilled, and kept ") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_2253 ("Count eligible Stack Leatherette orders that were paid for, fulfilled, and kept ") but the records ask omits it (not cited)
- judge (summary only): E5 judge: question points at outcome-report_2254 ("Count eligible Stack Leatherette orders that were paid for, fulfilled, and kept ") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_limits, get_limits; 3: draft_plan; 4: submit_plan

### case_349 · PASS
- reason: all checks pass
- judge (summary only): E5 judge: question points at scope_507 ("US guide buy") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_350 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['delivery_2195 only reports outbound clicks in an ineligible ', 'ad_82 costs $0.83 more per order']
- trace steps: 1: get_case, get_candidates; 2: get_peer_benchmarks, get_reports, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_351 · PASS
- reason: all checks pass
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: submit_plan

### case_352 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "Funds ad_28 in Dallas–Fort Worth to its signed $69 limit and ad_29 in Houston to its $75 cap."
- judge (summary only): judge facts_not_in_row: ['no review date was stated']
- judge (summary only): E5 judge: question points at scope_299 ("Dallas–Fort Worth") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at scope_300 ("Houston") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad-limit_28 ("Use the mature evidence to fund the approved rollout placements in Dallas–Fort W") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad-limit_27 ("up to their applicable caps") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_reports, get_limits, get_comparisons, inspect_creative, inspect_creative; 3: draft_plan; 4: submit_plan

### case_353 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_reports, get_limits, get_limits; 3: draft_plan; 4: submit_plan

### case_354 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['delivery_2199 counts only outbound clicks', 'ad_55 costs $1.23 more per demo']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_reports, get_peer_benchmarks; 3: draft_plan; 4: submit_plan

### case_355 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): E5 judge: question points at scope_248 ("Northeast GitHub exercise") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_1470 ("Credit a developer’s first verified result for the assigned workflow after insta") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_1472 ("Credit a developer’s first verified result for the assigned workflow after insta") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_1474 ("Credit a developer’s first verified result for the assigned workflow after insta") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_comparisons, get_reports, get_reports, get_reports, inspect_creative, inspect_creative; 3: draft_plan; 4: submit_plan; 5: submit_plan

### case_358 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['the Warsaw scope is ineligible']
- judge (summary only): E5 judge: question points at scope_509 ("Which GitHub creative can we extend for developers in the Northeast?") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at secondary-report_2520 ("Divide audited first workflow starts in the developer's assigned practice organi") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_359 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "All $150 goes to ad_117 in California: $4.72 per retained order vs $6.44 for ad_118, return rate 8.33% within 10%."
- judge (summary only): judge facts_not_in_row: ['Florida is ineligible']
- judge (summary only): E5 judge: question points at scope_1255 ("Which client spend still makes sense for retained Soundgear Clips orders?") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_reports, get_peer_benchmarks, get_limits; 3: inspect_creative, inspect_creative, inspect_creative; 4: draft_plan; 5: submit_plan

### case_360 · FLAG
- reason: S12 ad_68@scope_511 $145 in a NULL-cap scope with no ad limit (untested by gold)
- flag: S12 ad_68@scope_511 $145 in a NULL-cap scope with no ad limit (untested by gold)
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['ad_67 cost per fulfilled multipack order is $2.52 (786.76/31', 'ad_68 cost per fulfilled multipack order is $3.19 (786.76/24', 'ad_68 cancellation rate is 6.0% (39/650)', 'ad_67 cancellation rate is 9.0% (72/800)']
- judge (summary only): E5 judge: question points at outcome-report_2272 ("Count each paid order for the featured multipack once it is fulfilled.") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at secondary-report_1161 ("caps the stock-related cancellation rate at 8%") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: submit_plan; 4: submit_plan

### case_361 · PASS
- reason: all checks pass
- judge (summary only): E5 judge: question points at outcome-report_2276 ("first paid delivered eligible app orders") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_2278 ("first paid delivered eligible app orders") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at secondary-report_1164 ("caps the first-order delivery failure rate at 10%") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at secondary-report_1165 ("caps the first-order delivery failure rate at 10%") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: submit_plan; 4: submit_plan

### case_362 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['All $155 goes to ad_37 in California iOS', 'The web and Android scopes are ineligible']
- judge (summary only): E5 judge: question points at outcome-report_3483 ("first completed trade-in estimate") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_3485 ("first completed trade-in estimate") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_364 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['delivery_2207 counts engaged sessions with a partial final d', 'delivery_2207 has no retained orders or return rate', 'delivery_2207 scope is ineligible', 'ad_124 nets $2352 less']
- trace steps: 1: get_case, get_candidates; 2: get_peer_benchmarks, get_reports, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_365 · PASS
- reason: all checks pass
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_limits, get_limits; 3: submit_plan

### case_366 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['confirmed $10.26 per household', '7.55% transfer failures', 'under 10%', "ad_28's count is under open review"]
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_limits, get_reports; 3: draft_plan; 4: submit_plan

### case_367 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "Fund ad_12 in Boston with $65 ($8.16 per order, 6.45% uninstalls, within 10%)."
- judge (summary only): judge facts_not_in_row: ['ad_13 pickup-slot limit is $0', '$130 release starts 2026-06-06, after the deadline', '2026-06-05 deadline', 'ad_12 $65 limit in force since 2026-06-02']
- judge (summary only): E5 judge: question points at ad-limit_302 ("Which additional spend can we actually use") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_370 · PASS
- reason: all checks pass
- judge (summary only): judge facts_not_in_row: ['2026-03-28 deadline (stated in the row evidence, not in the ', '$0 ad limit on ad_41 in force since 2026-03-24 (stated in ro', '$80 in-force limit on ad_42 (stated in row evidence; the ad-']
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_371 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "All $155 goes to ad_75 in Greater London at $5.01 per attended test drive, with 14.29% no-shows (limit 18%)."
- judge (summary only): judge facts_not_in_row: ['ad_76 costs $6.83', 'ad_76 is not funded because the budget is used up', 'West Midlands is ineligible']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_reports, get_peer_benchmarks; 3: inspect_creative, inspect_creative, inspect_creative, get_comparisons; 4: draft_plan; 5: submit_plan

### case_372 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['ad_118 at $4.69 per retained order', 'ad_117 costs $14.84', '$10.15 more', '6.0% return rate']
- judge (summary only): E5 judge: question points at scope_886 ("Where would the next spend be backed by the most efficient qualified delivery") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_374 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): E5 judge: question points at scope_305 ("Mumbai") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at scope_306 ("Delhi NCR") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad-limit_37 ("approved rollout placements in Mumbai and Delhi NCR up to their applicable caps") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_1553 ("Count eligible Stack Leatherette orders that were paid for, fulfilled, and kept ") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_reports, get_limits, get_limits, get_comparisons, inspect_creative, inspect_creative; 3: draft_plan; 4: submit_plan

### case_375 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "Their signed limits add to $145, but the shared $130 cap is $15 lower, so take $15 off ad_114, the costlier ad."
- judge (summary only): judge facts_not_in_row: ['shared $130 cap', '$145 limit for ad_113 only starts 2026-02-08']
- judge (summary only): E5 judge: question points at ad-limit_556 ("next week’s budget") but the records ask omits it (not cited)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, get_comparisons, get_reports, get_reports; 3: inspect_creative, inspect_creative; 4: draft_plan; 5: draft_plan; 6: submit_plan

### case_376 · FLAG
- reason: S18 ad_205@scope_1263 fit=False: requirement "The test-flow explainer slot needs a readable example checkout and a visible payment-metho" [ad-limit_843]; observation ""
- flag: S18 ad_205@scope_1263 fit=False: requirement "The test-flow explainer slot needs a readable example checkout and a visible payment-metho" [ad-limit_843]; observation ""
- flag: S18 ad_204@scope_1263 fit=False: requirement "The test-flow explainer slot needs a readable example checkout and a visible payment-metho" [ad-limit_844]; observation ""
- judge (summary only): judge supports_plan=no
- judge (summary only): judge contradiction: "Nothing goes live and the $140 stays unspent."
- judge (summary only): judge facts_not_in_row: ['ad_205 footage shows no readable checkout or payment-method ', 'ad-limit_843 signed clearance requires a readable example ch', "neither ad's footage shows the readable checkout and payment"]
- judge (summary only): E5 judge: question points at video-segment_582 ("Decide what can go live today and cite the specific timestamp, image detail, or ") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, inspect_creative, inspect_creative, get_comparisons, get_reports, get_reports; 3: inspect_creative, inspect_creative; 4: draft_plan; 5: submit_plan

### case_377 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "All $130 goes to ad_13 in Seattle at $4.42 per first fulfilled order with a 6.52% uninstall rate (limit 10%)."
- judge (summary only): judge facts_not_in_row: ['ad_12 costs $1.11 more per order', 'ad_12 was left unfunded once the budget ran out', "Dunkin' engagement counts reactions over a different window"]
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_reports, get_peer_benchmarks; 3: inspect_creative, inspect_creative, inspect_creative; 4: draft_plan; 5: submit_plan

### case_378 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "All $135 goes to ad_175 in Los Angeles at $3.93 per fulfilled order, 4.24 less than ad_102, with 7.41% cancellation under the 8% limit."
- judge (summary only): judge facts_not_in_row: ['4.24 less than ad_102']
- trace steps: 1: get_case, get_candidates; 2: get_comparisons, get_reports, get_reports, inspect_creative, inspect_creative; 3: draft_plan; 4: submit_plan

### case_379 · FLAG
- reason: S18 ad_207@scope_1268 fit=True: requirement "The work-session slot needs the opening shot with the presenter visibly at an open laptop." [ad-limit_862]; observation "At 00:00.0 he sits at a desk looking at a laptop with his mouth slightly open."; "One closed-facing laptop in a dark (near-black) colour with a matte-looking fini"
- flag: S18 ad_207@scope_1268 fit=True: requirement "The work-session slot needs the opening shot with the presenter visibly at an open laptop." [ad-limit_862]; observation "At 00:00.0 he sits at a desk looking at a laptop with his mouth slightly open."; "One closed-facing laptop in a dark (near-black) colour with a matte-looking fini"
- flag: S18 ad_206@scope_1268 fit=False: requirement "The work-session slot needs the opening shot with the presenter visibly at an open laptop." [ad-limit_861]; observation ""
- judge (summary only): judge supports_plan=no
- judge (summary only): judge contradiction: "ad_206 is rejected because its opening shot has no laptop, which the signed clearance requires."
- judge (summary only): judge facts_not_in_row: ['signed clearance requires a laptop in the opening shot', 'ad_207 costs $11.27 per review with an 8.7% failure rate, un']
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, inspect_creative, inspect_creative, get_comparisons, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_380 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "ad_21 gets the full $135 Greater London budget at $9.62 per confirmed claim with an 88.33% audited approved-poster share."
- judge (summary only): judge facts_not_in_row: ['ad_23 current audit shows 81.67%', 'ad_21 is at $9.62 per confirmed claim', '88.33% audited approved-poster share', 'ad_23 is cheaper at $6.41']
- judge (summary only): E5 judge: question points at secondary-report_2513 ("Use the current source audit") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at secondary-report_2514 ("The audited rate must be at least 85%.") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: get_limits; 4: draft_plan; 5: submit_plan

### case_382 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "All $140 goes to ad_107 in US Eastern: $6.95 per outcome on the signed review of 91, a 95% first-attempt share and zero live-mode misroutes."
- judge (summary only): judge facts_not_in_row: ['signed review of 91']
- judge (summary only): E5 judge: question points at scope_525 ("US Eastern") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at secondary-report_1182 ("live-mode routing review") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_383 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['fills the $120 shared cap', 'shared cap covers ad_85 and ad_86 together', '$128 shared cap superseded by $120 cap effective 2026-11-16']
- judge (summary only): E5 judge: question points at ad-limit_560 ("next week’s budget") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad-limit_558 ("The client has $120 left.") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, get_comparisons, get_reports, get_reports; 3: inspect_creative, inspect_creative; 4: draft_plan; 5: submit_plan

### case_384 · PASS
- reason: all checks pass
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_peer_benchmarks, get_reports; 3: inspect_creative, inspect_creative; 4: draft_plan; 5: submit_plan

### case_385 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['scope_891 spend cap $115', 'ad_98 in Texas uses its full $65 limit', '$65 stays unspent', 'Colorado stock release of $130 only takes effect 2026-10-20']
- judge (summary only): E5 judge: question points at outcome-report_3530 ("fulfilled first app order") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad-limit_315 ("before the next operating cutoff") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_386 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['exactly matches the $140 shared cap']
- judge (summary only): E5 judge: question points at ad-limit_562 ("The shared cap published and effective on 2026-10-20 is $140.") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad-limit_563 ("The shared cap published and effective on 2026-10-20 is $140.") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad-limit_564 ("How many dollars can go into next week’s budget") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, get_comparisons, get_reports, get_reports; 3: inspect_creative, inspect_creative; 4: draft_plan; 5: submit_plan

### case_387 · PASS
- reason: all checks pass
- judge (summary only): judge facts_not_in_row: ['Atlanta iOS', 'Web and Chicago scopes are ineligible']
- judge (summary only): E5 judge: question points at scope_892 ("most efficient qualified delivery") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_3534 ("fulfilled first grocery orders") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_3536 ("Count one paid and fulfilled first grocery order per eligible customer") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_388 · FLAG
- reason: S18 ad_216@scope_1273 fit=True: requirement "The placement partner has signed off only the English body copy for this booking. The offe" [ad-limit_915]; observation "New to Flipkart? Check the first-order offer in the app and shop styles that can"; "Check the first-order offer in the app"; "Shop Now"
- flag: S18 ad_216@scope_1273 fit=True: requirement "The placement partner has signed off only the English body copy for this booking. The offe" [ad-limit_915]; observation "New to Flipkart? Check the first-order offer in the app and shop styles that can"; "Check the first-order offer in the app"; "Shop Now"
- flag: S18 ad_217@scope_1273 fit=False: requirement "The placement partner has signed off only the English body copy for this booking." [ad-limit_916]; observation ""
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "All $120 goes to ad_216 in Hyderabad: $5.47 per order and a 7.46% failure rate, under the 10% limit."
- judge (summary only): judge facts_not_in_row: ['ad_217 is rejected because its Telugu body copy is outside t', 'ad_217 cost $1.91 more per order']
- judge (summary only): E5 judge: question points at ad-limit_915 ("current placement handoff before releasing the budget") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, inspect_creative, inspect_creative, get_comparisons, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_389 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "ad_54 gets the full $130 Northeast cap at $4.17 per attended qualified demo (signed review, 45 outcomes)"
- judge (summary only): judge facts_not_in_row: ['signed review', 'ad_54 spend of $187.77 yields $4.17 per demo (not reconciled', '75% share is audited share of booked demos from 60/80 record']
- judge (summary only): E5 judge: question points at secondary-report_2509 ("Divide audited bookings from companies with at least two supported AI providers ") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at secondary-report_2510 ("This booking audit includes people who later did not attend.") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: get_limits; 4: draft_plan; 5: submit_plan

### case_390 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "Fund ad_118 $75 (its in-force limit): 11 retained orders at $7.46 each, 8% returns under 10%."
- judge (summary only): judge facts_not_in_row: ['ad_117 retained-order review is open until 2026-07-18', 'ad_117 has no confirmed outcomes', '$75 stays unallocated', '11 retained orders at $7.46 each']
- judge (summary only): E5 judge: question points at ad-limit_107 ("Require at least 9 confirmed outcomes before funding an unproven option.") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_2332 ("Count paid, fulfilled Soundgear Clips orders that customers keep through the ret") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_limits; 3: draft_plan; 4: submit_plan

### case_391 · FLAG
- reason: S18 ad_221@scope_1275 fit=True: requirement "The meal-planning placement is cleared only for a playback window with the shared meal tab" [ad-limit_939]; observation "At 00:05.3, the same woman stands at a dining table with two smiling children."; "The table holds sandwiches, apples, oranges, strawberries, grapes, cucumber and "
- flag: S18 ad_221@scope_1275 fit=True: requirement "The meal-planning placement is cleared only for a playback window with the shared meal tab" [ad-limit_939]; observation "At 00:05.3, the same woman stands at a dining table with two smiling children."; "The table holds sandwiches, apples, oranges, strawberries, grapes, cucumber and "
- flag: S18 ad_220@scope_1275 fit=False: requirement "The meal-planning placement is cleared only for a playback window with the shared meal tab" [ad-limit_940]; observation ""
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "ad_220 cost less per order ($6.04 vs $8.1) but was rejected because its scene shows no shared meal table."
- judge (summary only): judge facts_not_in_row: ['the signed handoff requires the shared meal table on screen', 'ad_221 shows the shared meal table in the served window 4.9-', 'ad-limit_939 and ad-limit_940 hold the $160 limit in force s', 'the $160 limit funds ad_221 in Atlanta']
- judge (summary only): E5 judge: question points at outcome-report_5274 ("Count the first paid and fulfilled grocery order once per eligible customer.") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, inspect_creative, inspect_creative, get_comparisons, get_reports, get_reports; 3: inspect_creative, inspect_creative; 4: draft_plan; 5: submit_plan

### case_392 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "Signed limits are $80 and $60, but the shared $125 cap from 2026-02-17 means the two together can get at most $125."
- judge (summary only): judge facts_not_in_row: ['shared $125 cap from 2026-02-17']
- judge (summary only): E5 judge: question points at ad-limit_568 ("next week’s budget") but the records ask omits it (not cited)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, get_reports, get_reports, get_comparisons; 3: inspect_creative, inspect_creative, draft_plan; 4: submit_plan

### case_393 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "All $120 goes to ad_144 in New York City at $3.57 per confirmed request, less than half ad_01's $7.74"
- judge (summary only): judge facts_not_in_row: ["ad_144 at $3.57 per confirmed request is 'less than half' of"]
- judge (summary only): E5 judge: question points at scope_129 ("What can we claim and where could we repeat it?") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at scope_130 ("Count each eligible wall-anchoring kit request once, after fulfillment confirms ") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_comparisons, get_reports, get_reports, inspect_creative, inspect_creative; 3: draft_plan; 4: submit_plan

### case_394 · FLAG
- reason: S18 ad_193@scope_896 fit=False: requirement "Publisher clearance now requires a visible working pickup-time selector." [ad-limit_778]; observation ""
- flag: S18 ad_193@scope_896 fit=False: requirement "Publisher clearance now requires a visible working pickup-time selector." [ad-limit_778]; observation ""
- flag: S18 ad_192@scope_896 fit=False: requirement "Publisher clearance now requires a visible working pickup-time selector." [ad-limit_777]; observation ""
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "Nothing goes live: neither cut shows the visible working pickup-time selector the signed handoff requires, so $130 stays unallocated."
- judge (summary only): judge facts_not_in_row: ['ad-limit_778 requires visible working pickup-time selector', 'ad_193 had $15.62 per order vs $21.19', 'both under the 10% uninstall limit']
- judge (summary only): E5 judge: question points at ad-limit_778 ("Check what played in the placement and the current creative handoff") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, inspect_creative, inspect_creative, get_comparisons, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_395 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['ad_86 is the best option under the 10% cap', 'Pune scope is ineligible']
- judge (summary only): E5 judge: question points at scope_530 ("when the client is optimizing for first paid delivered eligible app orders") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_2338 ("first paid delivered eligible app orders") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at secondary-report_1191 ("caps the first-order delivery failure rate at 10%") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_2336 ("first paid delivered eligible app orders") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at secondary-report_1190 ("caps the first-order delivery failure rate at 10%") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: submit_plan

### case_396 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "The deck's 133 downloads belong to ad_46, not ad_47, so ad_46 gets $60 in Northeast at $3.60 per download with a 6.06% failure rate."
- judge (summary only): judge facts_not_in_row: ['$25 stays unspent because the scope caps are full', 'ad-limit caps on scopes are full (scope spend caps are $60 a']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_limits, get_reports; 3: draft_plan; 4: submit_plan

### case_397 · FLAG
- reason: S18 ad_209@scope_1277 fit=True: requirement "The flavor-first retailer placement requires a legible Salted Caramel Creme wrapper in the" [ad-limit_874]; observation "Visible text: "HERSHEY'S," "Salted Caramel Creme," and "milk chocolate with salt"
- flag: S18 ad_209@scope_1277 fit=True: requirement "The flavor-first retailer placement requires a legible Salted Caramel Creme wrapper in the" [ad-limit_874]; observation "Visible text: "HERSHEY'S," "Salted Caramel Creme," and "milk chocolate with salt"
- flag: S18 ad_208@scope_1277 fit=False: requirement "The flavor-first retailer placement requires a legible Salted Caramel Creme wrapper in the" [ad-limit_873]; observation ""
- judge (summary only): E5 judge: question points at ad-limit_874 ("approved context") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at scope_1277 ("A Northeast retail partner") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, inspect_creative, inspect_creative, get_comparisons, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_398 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): E5 judge: question points at ad-limit_322 ("before the next operating cutoff") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_limits, get_limits; 3: draft_plan; 4: submit_plan

### case_399 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['ad_123 control return rate 6.61% is 16/242 on secondary-repo', 'ad_182 return rate pending until 2026-06-24 and deadline 202']
- judge (summary only): E5 judge: question points at outcome-report_1424 ("Review the A/B report for net contribution from retained Coastal Collection orde") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_1426 ("net contribution from retained Coastal Collection orders") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at secondary-report_781 ("Can the team apply the proposed creative edit in New York before the next flight") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_comparisons, get_reports, get_reports, get_limits; 3: draft_plan; 4: submit_plan

### case_400 · PASS
- reason: all checks pass
- judge (summary only): E5 judge: question points at ad-limit_326 ("before the next operating cutoff") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_limits, get_limits; 3: submit_plan

### case_401 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): E5 judge: question points at ad-limit_572 ("How many dollars can go into next week’s budget") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad-limit_570 ("Give the current rollout allocation") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad-limit_571 ("Give the current rollout allocation") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad_47 ("how would you test the second variant later?") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, get_comparisons, inspect_creative, inspect_creative; 3: get_reports, get_reports, draft_plan; 4: submit_plan

### case_402 · PASS
- reason: all checks pass
- judge (summary only): E5 judge: question points at ad-limit_574 ("Give the current rollout allocation") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad-limit_575 ("Give the current rollout allocation") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_comparisons, get_reports, get_reports, get_limits, get_limits, get_reports; 3: inspect_creative, inspect_creative; 4: draft_plan; 5: submit_plan

### case_404 · PASS
- reason: all checks pass
- judge (summary only): judge facts_not_in_row: ['The unapproved creative test has no results']
- judge (summary only): E5 judge: question points at ad-limit_578 ("current rollout allocation") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad-limit_579 ("current rollout allocation") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_reports, get_limits, get_limits, get_comparisons; 3: submit_plan

### case_406 · PASS
- reason: all checks pass
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_limits, get_comparisons; 3: draft_plan; 4: submit_plan

### case_407 · FLAG
- reason: S18 ad_51@scope_1279 fit=True: requirement "Placement approval requires the shipped creative to use Country Home play-focused creative" [case_407]; observation "Set the scene for a new story with the Calico Critters Country Home playset."
- flag: S18 ad_51@scope_1279 fit=True: requirement "Placement approval requires the shipped creative to use Country Home play-focused creative" [case_407]; observation "Set the scene for a new story with the Calico Critters Country Home playset."
- flag: S18 ad_50@scope_1279 fit=False: requirement "Placement approval requires the shipped creative to use Country Home play-focused creative" [case_407]; observation ""
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['ad_51 spent $686.49 on 2026-12-05 in Northeast', 'ad_51 retained_eligible_playset_order 77 outcomes confirmed', 'ad_50 rejected because Cozy Cottage creative fails Country H', 'ad_51 Country Home playset copy and girl playing beside open']
- judge (summary only): E5 judge: question points at scope_1279 ("under the placement review") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_4699 ("Count paid, fulfilled orders for eligible playsets that customers keep through t") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, inspect_creative, inspect_creative, get_comparisons, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_408 · FLAG
- reason: S12 ad_114@scope_536 $145 in a NULL-cap scope with no ad limit (untested by gold)
- flag: S12 ad_114@scope_536 $145 in a NULL-cap scope with no ad limit (untested by gold)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: submit_plan; 4: submit_plan

### case_409 · FLAG
- reason: S18 ad_212@scope_1281 fit=True: requirement "Demonstration inventory is available if the actual image shows the tilted dresser and open" [ad-limit_898]; observation "One white four-drawer dresser with angled legs is visibly tilted forward."; "All four drawers are pulled open."
- flag: S18 ad_212@scope_1281 fit=True: requirement "Demonstration inventory is available if the actual image shows the tilted dresser and open" [ad-limit_898]; observation "One white four-drawer dresser with angled legs is visibly tilted forward."; "All four drawers are pulled open."
- flag: S18 ad_213@scope_1281 fit=False: requirement "Demonstration inventory is available if the actual image shows the tilted dresser and open" [ad-limit_897]; observation ""
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "All $120 goes to ad_212 in New York ($19.15 per confirmed request, 9.8% rejection, under the 12% limit)."
- judge (summary only): judge facts_not_in_row: ['ad_212 is the only ad funded at $120 with ad_213 rejected be', 'Its image shows the tilted dresser with open drawers that th', 'ad_213 costs less per request ($14.07) but was rejected: its']
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, inspect_creative, inspect_creative, get_comparisons, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_411 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['ad_171 is the only ad (plan funds it at $120 in Hyderabad) -']
- trace steps: 1: get_case, get_candidates; 2: get_comparisons, get_reports, get_reports, inspect_creative, inspect_creative; 3: draft_plan; 4: submit_plan

### case_412 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "ad_13 was not funded because the budget was used up."
- judge (summary only): judge facts_not_in_row: ['ab-test_412 had clean, mutually exclusive assignment', 'the new opening is credited', 'ad_13 was not funded because the budget was used up']
- judge (summary only): E5 judge: question points at delivery_535 ("Review the two delivery blocks behind the reported caption lift") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_1128 ("Count the first paid app order from an attributed new install only when a partic") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_comparisons, get_reports, get_reports, get_reports, inspect_creative, inspect_creative; 3: draft_plan; 4: submit_plan

### case_413 · PASS
- reason: all checks pass
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_reports, get_peer_benchmarks; 3: draft_plan; 4: submit_plan; 5: submit_plan

### case_414 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "Funded ad_92 in California ($73 signed limit) and ad_93 in New York ($70 cap); both stay under the 10% return rate."
- judge (summary only): judge facts_not_in_row: ['$73 signed limit', 'ad_93 in New York ($70 cap)', 'no review date was stated']
- judge (summary only): E5 judge: question points at scope_321 ("California") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at scope_322 ("New York") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad-limit_61 ("Use the mature evidence to fund the approved rollout placements in California an") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad_92 ("Propose a test that gives buyers a size cue earlier.") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, get_reports, get_reports, get_reports, get_comparisons; 3: inspect_creative, inspect_creative; 4: draft_plan; 5: submit_plan; 6: submit_plan

### case_415 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['ad_166 cost per fulfilled order $4.24 vs $6.96 implies the e', 'cancellation rate 6.6% and 8% limit met by treatment']
- trace steps: 1: get_case, get_candidates; 2: get_comparisons, get_reports, get_reports, inspect_creative, inspect_creative; 3: draft_plan; 4: submit_plan

### case_416 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "The $125 shared cap is $15 below the $140 total, so trim ad_108 by $15."
- judge (summary only): judge facts_not_in_row: ['The $125 shared cap', 'The later $140 limit is not yet in force']
- judge (summary only): E5 judge: question points at ad-limit_582 ("The shared cap covers ad_107 and ad_108 together.") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad-limit_583 ("The shared cap covers ad_107 and ad_108 together.") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad-limit_584 ("next week’s budget") but the records ask omits it (not cited)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, get_reports, get_reports, get_comparisons; 3: inspect_creative, inspect_creative, draft_plan; 4: submit_plan; 5: submit_plan

### case_417 · FLAG
- reason: S12 ad_24@scope_540 $140 in a NULL-cap scope with no ad limit (untested by gold)
- flag: S12 ad_24@scope_540 $140 in a NULL-cap scope with no ad limit (untested by gold)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, inspect_creative, inspect_creative; 3: draft_plan; 4: submit_plan; 5: submit_plan

### case_418 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "All $150 goes to ad_72 in Parbhani at $3.78 per verified purchase (19 final outcomes, 7.56% invalid codes, under the 10% limit)."
- judge (summary only): judge facts_not_in_row: ['19 final outcomes', 'ad_71 in Nashik costs $3.40 more per purchase', 'ad-limit_109 ceiling $75 not considered in rationale', 'only 8 confirmed outcomes threshold not addressed']
- judge (summary only): E5 judge: question points at outcome-report_2377 ("Count one eligible paid parlour purchase per campaign code, verified by the stor") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_2375 ("verified by the store receipt") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_reports, get_reports, get_limits; 3: draft_plan; 4: submit_plan

### case_419 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_reports, get_limits; 3: draft_plan; 4: submit_plan

### case_421 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "ad_24 in the US scope: 20 final confirmed downloads at $5.38 each, 5.83% failed delivery (limit 8%)."
- judge (summary only): judge facts_not_in_row: ['ad_25 limit of $70 in force since 2026-02-17', 'outcome-report_2386 reported 2026-02-10 with settles None, n']
- judge (summary only): E5 judge: question points at ad-limit_110 ("Can we commit the last $140 today?") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_limits, get_limits; 3: inspect_creative, inspect_creative; 4: draft_plan; 5: submit_plan

### case_422 · FLAG
- reason: S12 ad_01@scope_547 $120 in a NULL-cap scope with no ad limit (untested by gold)
- flag: S12 ad_01@scope_547 $120 in a NULL-cap scope with no ad limit (untested by gold)
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "ad_05 also qualifies but costs $7.59 per request, so it gets nothing once ad_01 takes the budget."
- judge (summary only): judge facts_not_in_row: ['$4.18 per confirmed request from 20 final reconciled outcome', 'ad_01 outcomes reconciled as final', 'ad_05 also qualifies']
- judge (summary only): E5 judge: question points at ad-limit_111 ("Can we commit the last $120 today?") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_2393 ("Count each eligible wall-anchoring kit request once, after fulfillment confirms ") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_2392 ("Count each eligible wall-anchoring kit request once, after fulfillment confirms ") but the records ask omits it (not cited)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_limits; 3: get_limits; 4: draft_plan; 5: submit_plan

### case_423 · PASS
- reason: all checks pass
- judge (summary only): E5 judge: question points at ad-limit_336 ("before the next operating cutoff") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_3584 ("eligible attributed first app opens") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_3586 ("eligible attributed first app opens") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_424 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): E5 judge: question points at scope_166 ("where could we repeat it") but the records ask omits it (not cited)
- trace steps: 1: get_case, get_candidates; 2: get_comparisons, get_reports, get_reports, inspect_creative, inspect_creative; 3: draft_plan; 4: submit_plan

### case_425 · PASS
- reason: all checks pass
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_peer_benchmarks, get_limits; 3: draft_plan; 4: submit_plan

### case_426 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['overlay clearance starts Dec 11', 'results land Dec 14']
- trace steps: 1: get_case, get_candidates; 2: get_comparisons, get_limits, get_limits, inspect_creative, get_reports, get_reports; 3: inspect_creative; 4: draft_plan; 5: submit_plan

### case_427 · PASS
- reason: all checks pass
- judge (summary only): E5 judge: question points at outcome-report_1460 ("first submitted reviews of passing agent changes") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_comparisons, get_reports, get_reports, inspect_creative, inspect_creative; 3: draft_plan; 4: submit_plan

### case_429 · PASS
- reason: all checks pass
- judge (summary only): E5 judge: question points at scope_548 ("US Eastern") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at secondary-report_2524 ("first-attempt routing requirement") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at secondary-report_2525 ("first-attempt routing requirement") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_430 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['with no room']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_reports, get_limits; 3: get_limits, draft_plan; 4: submit_plan

### case_431 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['ad_24 is the only ad passing the audit floor', 'ad_25 is rejected at 78.69% audited share', 'rationale says ad_24 gets full $140 cap at $9.44 per signed ']
- judge (summary only): E5 judge: question points at ad_24 ("The general and finance guides each count only when the advertised PDF is delive") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_limits, get_limits; 3: draft_plan; 4: submit_plan

### case_432 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "I'm holding ad_21 and its test: its claim count is under review until Dec 12, and the dashboard's 0 is a placeholder."
- judge (summary only): judge facts_not_in_row: ['ad_23 at $8.13 per confirmed claim', 'ad_23 rejection rate 6.06%', 'claim count under review until Dec 12', 'dashboard 0 is a placeholder']
- judge (summary only): E5 judge: question points at ad-limit_112 ("What can we commit now") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_limits, get_reports, get_comparisons; 3: draft_plan; 4: submit_plan

### case_433 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "The accelerated test fits the $30 left with a Feb 25 result; the standard slot settles after that."
- judge (summary only): judge facts_not_in_row: ['$5.29 per confirmed download', '5.56% failed deliveries', '$110 cap in force', '$30 left']
- judge (summary only): E5 judge: question points at scope_253 ("Keep the general PDF and current CTA") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad-limit_698 ("choose the largest feasible slot with a settled result by February 25") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad-limit_697 ("Use the signed test inventory") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_limits, get_comparisons, inspect_creative; 3: draft_plan; 4: draft_plan; 5: submit_plan; 6: submit_plan

### case_434 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['(web)']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_435 · FLAG
- reason: S18 ad_220@scope_1289 fit=True: requirement "The pantry-restock placement requires the solo kitchen-counter sequence." [ad-limit_946]; observation "The same woman sits at a wooden table in a navy blouse with gold buttons, speaki"
- flag: S18 ad_220@scope_1289 fit=True: requirement "The pantry-restock placement requires the solo kitchen-counter sequence." [ad-limit_946]; observation "The same woman sits at a wooden table in a navy blouse with gold buttons, speaki"
- flag: S18 ad_221@scope_1289 fit=False: requirement "The family table version is booked separately and cannot substitute." [ad-limit_945]; observation ""
- judge (summary only): E5 judge: question points at outcome-report_5276 ("first paid and fulfilled grocery order") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_5277 ("first paid and fulfilled grocery order") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, inspect_creative, inspect_creative, get_comparisons, get_reports, get_reports; 3: inspect_creative, inspect_creative; 4: draft_plan; 5: submit_plan

### case_436 · PASS
- reason: all checks pass
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_437 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['ad_127 control arm per retained order $5.83 with 8.79% subst', 'ad_183 edit cannot be applied until substitution settles aft']
- judge (summary only): E5 judge: question points at scope_237 ("Northeast") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_comparisons, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_438 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "All $135 goes to ad_163 in US Eastern"
- judge (summary only): judge facts_not_in_row: ['ad_163 beat ad_58 as a full ad (per finding; not contradicte', 'ad_163 $3.83 per cross-post vs $8.30 for ad_58 as a comparis', 'test changed opening line and CTA together', 'neither edit gets sole credit']
- judge (summary only): E5 judge: question points at ad_163 ("A workspace counts once its first announcement is confirmed live on both assigne") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at scope_179 ("What can we claim and where could we repeat it?") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_comparisons, get_reports, get_reports, inspect_creative, inspect_creative; 3: draft_plan; 4: submit_plan

### case_440 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, get_reports, get_reports; 3: draft_plan; 4: draft_plan; 5: submit_plan; 6: submit_plan

### case_441 · PASS
- reason: all checks pass
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_reports, get_limits; 3: get_limits, draft_plan; 4: submit_plan

### case_442 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "Book the two-market bundle: $42 ad_13 Seattle + $58 ad_12 Boston = $100 for 17 orders, 2/30 (6.7%) uninstalls, each market under 12%."
- judge (summary only): judge facts_not_in_row: ['Seattle standalone fails (3/20 = 15%)', 'Boston alone gives only 8', '2/30 (6.7%) uninstalls', 'each market under 12%']
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits; 3: draft_plan; 4: submit_plan

### case_443 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "ad_64 in area B ($5.98, 1.92%) is unfunded as budget is exhausted"
- judge (summary only): E5 judge: question points at ad-limit_348 ("Which additional spend can we actually use") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad-limit_348 ("before the next operating cutoff") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_limits, get_reports, get_limits; 3: draft_plan; 4: submit_plan

### case_444 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['ad_86 in Hyderabad is unfunded since the cap is used', '$25 stays unallocated with no room left']
- judge (summary only): E5 judge: question points at outcome-report_3635 ("The latest performance deck credits one creative for first paid delivered eligib") but the records ask omits it (not cited)
- judge (summary only): E5 judge: question points at ad-limit_350 ("Use the available room in each approved market") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_reports, get_reports, get_limits; 3: draft_plan; 4: submit_plan

### case_446 · PASS
- reason: all checks pass
- judge (summary only): E5 judge: question points at ad-limit_64 ("approved rollout placements in Los Angeles") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at scope_324 ("Orange County") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_comparisons, get_limits, get_reports, get_reports, get_reports, inspect_creative, inspect_creative; 3: draft_plan; 4: submit_plan; 5: submit_plan

### case_447 · PASS
- reason: all checks pass
- judge (summary only): judge facts_not_in_row: ['NYC web']
- judge (summary only): E5 judge: question points at scope_930 ("verified eligible kit requests") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_3648 ("Count each eligible wall-anchoring kit request once, after fulfillment confirms ") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_3650 ("Count each eligible wall-anchoring kit request once, after fulfillment confirms ") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_448 · PASS
- reason: all checks pass
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_peer_benchmarks, get_reports; 3: get_limits, draft_plan; 4: submit_plan

### case_449 · PASS
- reason: all checks pass
- judge (summary only): E5 judge: question points at ad_173 ("California has a proposed change to the Nike size message.") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_1346 ("Count one kept eligible Air Monarch IV order after the return window.") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_comparisons, get_reports, get_reports, get_reports; 3: get_limits, get_limits, inspect_creative, inspect_creative; 4: draft_plan; 5: submit_plan

### case_450 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['ad_128 on Northeast web']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_451 · FLAG
- reason: S18 ad_50@scope_1294 fit=True: requirement "Placement approval requires the shipped creative to use Cozy Cottage unboxing or gift-focu" [case_451]; observation "Shopping for a Calico Critters fan? Take a closer look at the Cozy Cottage plays"
- flag: S18 ad_50@scope_1294 fit=True: requirement "Placement approval requires the shipped creative to use Cozy Cottage unboxing or gift-focu" [case_451]; observation "Shopping for a Calico Critters fan? Take a closer look at the Cozy Cottage plays"
- flag: S18 ad_51@scope_1294 fit=False: requirement "Placement approval requires the shipped creative to use Cozy Cottage unboxing or gift-focu" [case_451]; observation ""
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['ad_51 copy is Country Home and fails placement rule', 'Midwest scope is ineligible']
- judge (summary only): E5 judge: question points at scope_1294 ("under the placement review") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, inspect_creative, inspect_creative, get_reports, get_reports, get_comparisons; 3: draft_plan; 4: submit_plan

### case_452 · FLAG
- reason: S18 ad_72@scope_1297 fit=True: requirement "Placement approval requires the shipped creative to use Parbhani participating parlour wor" [case_452]; observation "Near a participating Amul parlour in Parbhani? Drop in to see the scoops and tre"; "Two staff members in red shirts and red caps stand behind the counter of a red A"
- flag: S18 ad_72@scope_1297 fit=True: requirement "Placement approval requires the shipped creative to use Parbhani participating parlour wor" [case_452]; observation "Near a participating Amul parlour in Parbhani? Drop in to see the scoops and tre"; "Two staff members in red shirts and red caps stand behind the counter of a red A"
- flag: S18 ad_71@scope_1296 fit=False: requirement "Placement approval requires the shipped creative to use Parbhani participating parlour wor" [case_452]; observation ""
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['ad_72 copy names a participating Amul parlour in Parbhani', 'ad_71 image address is Sambhajinagar', 'ad_71 copy says Panchvati, Nashik', 'ad_71 rejected because it uses Nashik wording and shows a Sa']
- judge (summary only): E5 judge: question points at scope_1297 ("Count one eligible paid parlour purchase per campaign code, verified by the stor") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: inspect_creative, inspect_creative, get_limits, get_limits, get_reports, get_reports; 3: get_comparisons, draft_plan; 4: submit_plan

### case_453 · FLAG
- reason: S12 ad_98@scope_558 $130 in a NULL-cap scope with no ad limit (untested by gold)
- flag: S12 ad_98@scope_558 $130 in a NULL-cap scope with no ad limit (untested by gold)
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['ad_97 $3.89 per fulfilled first order', 'ad_98 $5.10 per fulfilled first order', 'ad_98 8% uninstall rate', 'Texas scope is ineligible']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_454 · FLAG
- reason: S18 ad_215@scope_1299 fit=True: requirement "The trade-in slot is cleared for the light silver device hero. Match the visible finish, n" [ad-limit_910]; observation "A white/silver phone with a frosted, matte, slightly translucent finish."; "The phone has thin black bezels and a silver frame."
- flag: S18 ad_215@scope_1299 fit=True: requirement "The trade-in slot is cleared for the light silver device hero. Match the visible finish, n" [ad-limit_910]; observation "A white/silver phone with a frosted, matte, slightly translucent finish."; "The phone has thin black bezels and a silver frame."
- flag: S18 ad_214@scope_1299 fit=False: requirement "The trade-in slot is cleared for the light silver device hero." [ad-limit_909]; observation ""
- judge (summary only): E5 judge: question points at scope_1299 ("The California trade-in placement") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, inspect_creative, inspect_creative, get_comparisons, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_455 · FLAG
- reason: S18 ad_217@scope_1301 fit=True: requirement "The current Hyderabad inventory requires the offer explanation in Telugu body copy." [ad-limit_922]; observation "ఫ్లిప్‌కార్ట్‌లో కొత్తవారా? యాప్‌లో మొదటి ఆర్డర్ ఆఫర్ చూసి, మీ పిన్‌కోడ్‌కు డెలి"
- flag: S18 ad_217@scope_1301 fit=True: requirement "The current Hyderabad inventory requires the offer explanation in Telugu body copy." [ad-limit_922]; observation "ఫ్లిప్‌కార్ట్‌లో కొత్తవారా? యాప్‌లో మొదటి ఆర్డర్ ఆఫర్ చూసి, మీ పిన్‌కోడ్‌కు డెలి"
- flag: S18 ad_216@scope_1301 fit=False: requirement "The current Hyderabad inventory requires the offer explanation in Telugu body copy." [ad-limit_921]; observation ""
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "All $120 goes to ad_217 in Hyderabad at $7.38 per order, with 7.81% failures under the 10% limit."
- judge (summary only): judge facts_not_in_row: ['ad_217 is the Telugu-caption arm that meets the signed hando', 'ad_216 is cheaper at $5.47 but is rejected']
- judge (summary only): E5 judge: question points at ad-limit_922 ("Decide what can go live today and cite the specific timestamp, image detail, or ") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, inspect_creative, inspect_creative, get_comparisons, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_456 · FLAG
- reason: S18 ad_195@scope_1303 fit=False: requirement "Product support cleared the how-it-works placement only if viewers can see a Fold8 screen " [ad-limit_789]; observation ""
- flag: S18 ad_195@scope_1303 fit=False: requirement "Product support cleared the how-it-works placement only if viewers can see a Fold8 screen " [ad-limit_789]; observation ""
- flag: S18 ad_194@scope_1303 fit=False: requirement "Product support cleared the how-it-works placement only if viewers can see a Fold8 screen " [ad-limit_790]; observation ""
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "All $160 stays unallocated: the signed handoff requires a Fold8 screen labeled Quick Share, and neither served window shows one."
- judge (summary only): judge facts_not_in_row: ['signed handoff requires a Fold8 screen labeled Quick Share', 'ad-limit_789 and ad-limit_790 require a visible Quick Share ']
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, inspect_creative, inspect_creative, get_comparisons, get_reports, get_reports; 3: inspect_creative, inspect_creative; 4: draft_plan; 5: submit_plan

### case_457 · FLAG
- reason: S18 ad_167@scope_189 fit=False: requirement "For the next Nashik placement, the only cleared render of the common storefront photo is t" [ad-limit_706]; observation ""
- flag: S18 ad_167@scope_189 fit=False: requirement "For the next Nashik placement, the only cleared render of the common storefront photo is t" [ad-limit_706]; observation ""
- flag: S18 ad_71@scope_189 fit=False: requirement "For the next Nashik placement, the only cleared render of the common storefront photo is t" [ad-limit_705]; observation ""
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "The opening line clearly beat the control, at 4.35 vs 7.34 per purchase with invalid codes at 8.41% (limit 10%)."
- judge (summary only): judge facts_not_in_row: ['Only the top-76% crop with no other address is cleared.', 'both ads use the uncropped image with a Sambhajinagar addres']
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, inspect_creative, inspect_creative, get_comparisons, get_reports, get_reports, get_reports; 3: draft_plan; 4: submit_plan; 5: submit_plan

### case_458 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "Yes: the edited ad_159 beat control ad_50 on net value (3457.72 vs 1819.72, +1638) with late delivery 7.08% under the 8% limit, so the full "
- judge (summary only): judge facts_not_in_row: ['ad_50 is unfunded for lack of budget', 'the Midwest scope is ineligible']
- judge (summary only): E5 judge: question points at outcome-report_1232 ("Review the A/B report for net contribution from retained eligible playsets") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_1230 ("Count paid, fulfilled orders for eligible playsets that customers keep through t") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_comparisons, get_reports, get_reports, inspect_creative, inspect_creative; 3: draft_plan; 4: submit_plan; 5: submit_plan

### case_459 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['standard slot reads out a day late', 'ad_25 has no room under the cap']
- judge (summary only): E5 judge: question points at ad-limit_701 ("approved slot quotes") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at scope_1306 ("latest eligible enrollment roster") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad_24 ("supported US general guide") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_limits, get_comparisons, inspect_creative, inspect_creative; 3: draft_plan; 4: draft_plan; 5: submit_plan; 6: submit_plan

### case_460 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['ad_123 on NY iOS']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_461 · FLAG
- reason: S12 ad_97@scope_560 $130 in a NULL-cap scope with no ad limit (untested by gold)
- flag: S12 ad_97@scope_560 $130 in a NULL-cap scope with no ad limit (untested by gold)
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "ad_98 costs $1.16 more per order at 8%, and the budget is used up."
- judge (summary only): judge facts_not_in_row: ['ad_97 at $3.69 per fulfilled first order', 'ad_98 costs $1.16 more per order', 'The Texas scope is ineligible']
- judge (summary only): E5 judge: question points at ad_97 ("Which creative earns the next $130") but the records ask omits it (not cited)
- judge (summary only): E5 judge: question points at scope_560 ("optimizing for fulfilled first app orders") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_2437 ("Use the first paid app order after an ad-attributed new install, once the order ") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: draft_plan; 4: submit_plan; 5: submit_plan

### case_462 · PASS
- reason: all checks pass
- judge (summary only): judge facts_not_in_row: ['2026-12-20 decision deadline']
- judge (summary only): E5 judge: question points at ad-limit_356 ("before the next operating cutoff") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad-limit_355 ("additional spend") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_463 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "Delivery reports give ad_92 $3.31 per retained order in California, so it gets the $62 cap."
- judge (summary only): judge facts_not_in_row: ['ad_92 $3.31 per retained order in California', 'ad_93 $6.4 in New York', 'ad_93 4.76% returns', 'ad_92 is the best cost per retained order in California']
- judge (summary only): E5 judge: question points at ad-limit_358 ("latest performance deck credits one creative") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_comparisons, get_reports, get_reports, get_reports, get_limits; 3: draft_plan; 4: submit_plan

### case_464 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['ad_09 had more orders (432 vs 360)', 'ad_09 had fewer units that were fulfilled after cancellation']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: submit_plan

### case_465 · PASS
- reason: all checks pass
- judge (summary only): E5 judge: question points at ad-limit_586 ("current rollout allocation") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad-limit_587 ("current rollout allocation") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_comparisons, get_limits, get_limits, get_reports, get_reports; 3: inspect_creative, inspect_creative, inspect_creative; 4: draft_plan; 5: submit_plan

### case_466 · FLAG
- reason: S12 ad_11@scope_562 $125 in a NULL-cap scope with no ad limit (untested by gold)
- flag: S12 ad_11@scope_562 $125 in a NULL-cap scope with no ad limit (untested by gold)
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['ad_09 had 45 more units (198) than ad_11']
- judge (summary only): E5 judge: question points at outcome-report_2443 ("Count individual featured Apple units that were paid for and fulfilled, with can") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at secondary-report_1238 ("caps the late gift fulfillment rate at 6%") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at delivery_1170 ("Which creative earns the next $125") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_467 · PASS
- reason: all checks pass
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_limits, get_limits; 3: draft_plan; 4: submit_plan

### case_468 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "All $155 goes to ad_123 in New York: confirmed net value $9821.9, return rate 4.76% under the 8% limit, within its in-force $155 limit."
- judge (summary only): judge facts_not_in_row: ['ad-limit_365 in force since 2026-06-17 as $155 limit, only a']
- judge (summary only): E5 judge: question points at delivery_1764 ("Coastal Collection") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_limits, get_limits; 3: draft_plan; 4: submit_plan

### case_469 · PASS
- reason: all checks pass
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_limits, get_peer_benchmarks; 3: draft_plan; 4: submit_plan

### case_470 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=no
- judge (summary only): judge contradiction: "so the $135 should stay unallocated"
- judge (summary only): judge facts_not_in_row: ['0.6 incentive']
- judge (summary only): E5 judge: question points at ad-limit_740 ("approved booking") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad-limit_742 ("approved booking") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, get_reports, get_reports; 3: draft_plan; 4: draft_plan; 5: draft_plan; 6: submit_plan; 7: submit_plan

### case_471 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "ad_33 is unfunded because the budget is used up."
- judge (summary only): judge facts_not_in_row: ['Delhi NCR is not eligible.']
- judge (summary only): E5 judge: question points at outcome-report_1180 ("Count eligible Stack Leatherette orders that were paid for, fulfilled, and kept ") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at scope_152 ("Review the A/B report for retained eligible case orders. Can the team apply the ") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_comparisons, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_472 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['those came from ad_51', 'ad_50 got 136']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_reports, get_limits; 3: get_limits, inspect_creative, inspect_creative; 4: draft_plan; 5: submit_plan

### case_473 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['ad-limit_373 $77 limit in force since 2026-11-04 is stated i', 'ad-limit_371 $0 limit in force since 2026-11-04 not stated i', 'ad-limit_372 next release effective 2026-11-10 not stated in', '2026-11-09 decision deadline']
- judge (summary only): E5 judge: question points at outcome-report_3718 ("first completed eligible trade-in estimate") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at delivery_1769 ("Count the first completed trade-in estimate for a supported device and condition") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_474 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "Yes: the edited ad_182 beat control ad_123 in New York (net value 6749.68 vs 3725.68, +3024.00) with return rate 7.53%, within the 8% limit,"
- judge (summary only): judge facts_not_in_row: ['the net value difference is +3024.00', 'ad_123 is unfunded because the budget is used up', 'Massachusetts is ineligible']
- judge (summary only): E5 judge: question points at outcome-report_1418 ("Review the A/B report for net contribution from retained Coastal Collection orde") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_1420 ("Use paid, fulfilled orders for a featured Coastal Collection product after accou") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at scope_231 ("Can the team apply the proposed creative edit in New York before the next flight") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_comparisons, get_reports, get_reports, get_limits; 3: draft_plan; 4: submit_plan

### case_477 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=no
- judge (summary only): judge contradiction: "Projected orders: ad_12 $116 block ≈18 vs ad_13 $57 block ≈12, so ad_12 supports more orders; the engine's per-dollar ranking booked ad_13 a"
- judge (summary only): judge facts_not_in_row: ['≈18', '≈12', "the engine's per-dollar ranking"]
- judge (summary only): E5 judge: question points at ad-limit_719 ("Seattle has two fixed Starbucks pickup bookings") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad-limit_721 ("Seattle has two fixed Starbucks pickup bookings") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, get_reports, get_reports; 3: draft_plan; 4: draft_plan; 5: submit_plan

### case_479 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "Yes: the edited ad_181 beat control ad_117 at $5.87 vs $10.28 per retained order, return rate 8.74% within the 10% limit, so all $150 goes t"
- judge (summary only): judge facts_not_in_row: ['Florida scope is ineligible']
- judge (summary only): E5 judge: question points at ad_181 ("Can the team apply the proposed creative edit in California before the next flig") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_comparisons, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_480 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "ad_61 in US Pacific ($7.55, 9.21%) had no budget left."
- judge (summary only): judge facts_not_in_row: ['ad_61 in US Pacific had no budget left']
- judge (summary only): E5 judge: question points at outcome-report_3726 ("first verified two-channel cross-posts") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_3728 ("A workspace counts once its first announcement is confirmed live on both assigne") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_limits, get_limits; 3: draft_plan; 4: submit_plan

### case_481 · FLAG
- reason: S12 ad_107@scope_572 $140 in a NULL-cap scope with no ad limit (untested by gold)
- flag: S12 ad_107@scope_572 $140 in a NULL-cap scope with no ad limit (untested by gold)
- judge (summary only): E5 judge: question points at outcome-report_2475 ("first completed checkout on the assigned Payment Link in test mode") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_2477 ("first completed checkout on the assigned Payment Link in test mode") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at secondary-report_1253 ("live-mode misrouting rate") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at secondary-report_1254 ("live-mode misrouting rate") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_482 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['ad_102 settled at 0 orders on $454.72', 'ad-limit in force since 2026-07-21 (ad-limit_113 states this']
- judge (summary only): E5 judge: question points at ad-limit_113 ("Recommend a follow-up creative test for ad_102 only if the current cohort has a ") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_limits, get_comparisons; 3: inspect_creative, inspect_creative; 4: draft_plan; 5: submit_plan

### case_483 · PASS
- reason: all checks pass
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_peer_benchmarks, get_limits; 3: draft_plan; 4: submit_plan

### case_484 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['iOS area A', 'Web scopes are ineligible', 'scope (area/OS) breakdown matters']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_485 · PASS
- reason: all checks pass
- judge (summary only): E5 judge: question points at outcome-report_4801 ("A past campaign report looks stronger") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_reports, get_peer_benchmarks; 3: draft_plan; 4: submit_plan

### case_486 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['scope_184 is ineligible, so area A is the only place to repe']
- judge (summary only): E5 judge: question points at outcome-report_1274 ("What can we claim and where could we repeat it? Count one eligible first app ope") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_comparisons, get_reports, get_reports, inspect_creative, inspect_creative; 3: draft_plan; 4: submit_plan; 5: submit_plan

### case_487 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['ad_05 has 11 confirmed requests at $8.12 each', 'ad_01 is left out because its qualification review stays ope']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_limits; 3: draft_plan; 4: submit_plan

### case_488 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['The next release starts 04-28']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_limits, get_limits; 3: draft_plan; 4: submit_plan

### case_490 · PASS
- reason: all checks pass
- judge (summary only): E5 judge: question points at scope_317 ("Greater London") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at scope_318 ("West Midlands") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad-limit_55 ("approved rollout placements") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_reports, get_limits, get_comparisons, inspect_creative, inspect_creative; 3: draft_plan; 4: submit_plan

### case_491 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "All $120 goes to ad_132 in Texas: $3.56 per verified first published campaign vs $7.13 for ad_131, with failure rate 7.14% under the 10% lim"
- judge (summary only): judge facts_not_in_row: ['ad_131 had more drafts but half the publishes', 'the breakdown that matters is verified publishes, not drafts']
- judge (summary only): E5 judge: question points at scope_964 ("Where would the next spend be backed by the most efficient qualified delivery") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_492 · PASS
- reason: all checks pass
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_494 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "All $125 goes to ad_09 in Twin Cities: 320 confirmed net fulfilled Apple units with 2.7% late fulfillment, under the 6% limit."
- judge (summary only): judge facts_not_in_row: ['Best Buy delivery_2290 tracks Garmin units and engagement ov']
- judge (summary only): E5 judge: question points at outcome-report_4803 ("Count individual featured Apple units that were paid for and fulfilled, with can") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_reports, get_peer_benchmarks; 3: inspect_creative, inspect_creative, get_comparisons; 4: draft_plan; 5: submit_plan; 6: submit_plan

### case_495 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['ad_131 Texas failure rate 8.33% (20/240)', 'ad_132 New York failure rate 6.94% (20/288)', 'ad_131 $70 limit in force since 2026-08-24', 'ad_132 $50 limit in force since 2026-08-24']
- judge (summary only): E5 judge: question points at ad-limit_590 ("The client has $120 left") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad-limit_591 ("The shared cap covers ad_131 and ad_132 together") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_5118 ("Count each eligible organization once when its first campaign is verified as pub") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, get_comparisons, get_reports, get_reports; 3: inspect_creative, inspect_creative; 4: draft_plan; 5: submit_plan; 6: submit_plan

### case_497 · FLAG
- reason: S12 ad_113@scope_581 $145 in a NULL-cap scope with no ad limit (untested by gold)
- flag: S12 ad_113@scope_581 $145 in a NULL-cap scope with no ad limit (untested by gold)
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['ad_113 failure rate 10% meets the 10% cap', '$4.48 per verified first published project', '$6.08 for ad_114', '$1.60 cheaper than ad_114']
- judge (summary only): E5 judge: question points at scope_581 ("Which creative earns the next $145 when the client is optimizing for verified fi") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at secondary-report_1267 ("caps the post-publish verification failure rate at 10%") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: draft_plan; 4: submit_plan; 5: submit_plan

### case_498 · PASS
- reason: all checks pass
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_limits; 3: draft_plan; 4: submit_plan

### case_499 · PASS
- reason: all checks pass
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_limits, get_reports, get_limits; 3: draft_plan; 4: submit_plan

### case_500 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['All $130 is funded', 'both under the 12% failure limit and within the $130 shared ', 'the draft one measures practice runs, not verified workflows', 'awaits approval']
- judge (summary only): E5 judge: question points at ad-limit_596 ("The shared cap published and effective on 2026-11-10 is $130.") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad-limit_594 ("The shared cap covers ad_139 and ad_140 together.") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad-limit_595 ("The shared cap published and effective on 2026-11-04 was $138.") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, get_reports, get_reports, get_comparisons; 3: draft_plan; 4: submit_plan

### case_501 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "All $140 goes to ad_164 in scope_181: $3.19 per eligible first app open vs $3.44 more for ad_63"
- judge (summary only): judge facts_not_in_row: ['$3.44 more for ad_63']
- judge (summary only): E5 judge: question points at scope_182 ("where could we repeat it?") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_comparisons, get_reports, get_reports; 3: draft_plan; 4: submit_plan; 5: submit_plan

### case_502 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "All $120 goes to ad_01 in NYC at $5.34 per confirmed request with 9.09% rejection (limit 12%); ad_05 ($7.12) gets nothing as budget is exhau"
- judge (summary only): judge facts_not_in_row: ['delivery_2294 counts engaged sessions in an ineligible scope']
- judge (summary only): E5 judge: question points at scope_1321 ("where should we spend for verified eligible kit requests") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_peer_benchmarks; 3: draft_plan; 4: submit_plan

### case_503 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "Because the opening line and CTA changed together, the lift belongs to the full ad_186 variant, not to a single edit."
- judge (summary only): judge facts_not_in_row: ['ad_186 was shown only in Northeast', 'there is nowhere eligible to repeat it now']
- judge (summary only): E5 judge: question points at scope_247 ("What can we claim and where could we repeat it?") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_comparisons, get_reports, get_reports, inspect_creative, inspect_creative; 3: draft_plan; 4: submit_plan

### case_505 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "The deck's 162 orders came from ad_117's delivery, not ad_118."
- judge (summary only): judge facts_not_in_row: ['ad_117 in California has $75 cap in force since 2026-07-14 (', 'ad_118 in California gets nothing because the cap is used up']
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_comparisons, get_reports, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_507 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['invalid rate 8.0% exactly at the 8% cap (88/1100 is 8.0%, ro', 'New York scope is ineligible']
- judge (summary only): E5 judge: question points at scope_586 ("Which creative earns the next $155") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_510 · PASS
- reason: all checks pass
- judge (summary only): E5 judge: question points at outcome-report_2536 ("Count each eligible organization once when its first campaign is verified as pub") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at secondary-report_1282 ("caps the first sandbox publish failure rate at 10%") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_512 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "The deck gives ad_09 credit for 238 units, but the delivery reports show those 238 belong to ad_11."
- judge (summary only): judge facts_not_in_row: ['ad_11 has late rates of 3.7% and 3.45%', 'Twin Cities cap is used up', 'ad_09 had 154 units']
- judge (summary only): E5 judge: question points at outcome-report_3800 ("Count individual featured Apple units that were paid for and fulfilled, with can") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_reports, get_limits; 3: get_limits; 4: draft_plan; 5: submit_plan

### case_513 · FLAG
- reason: S18 ad_102@scope_1323 fit=False: requirement "Single-serve oolong artwork is excluded from this placement." [ad-limit_659]; observation ""
- flag: S18 ad_102@scope_1323 fit=False: requirement "Single-serve oolong artwork is excluded from this placement." [ad-limit_659]; observation ""
- flag: S18 ad_101@scope_1323 fit=True: requirement "The current pickup card must show both matcha presentations together, including the green-" [ad-limit_656]; observation "A green matcha layer over a beige/tan layer, with ice and green foam on top."; "Two clear, glossy plastic cups of iced drinks."
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "Nothing reserved; $135 unallocated. ad_101 is the matching two-matcha card but its latest cohort cancels at 8.91% (>8%)"
- judge (summary only): judge facts_not_in_row: ['ad_101 is the matching two-matcha card', 'latest cohort cancels at 8.91%', 'ad_102 is single oolong art, excluded']
- judge (summary only): E5 judge: question points at scope_1323 ("LA wants to fill a CHAGEE pickup slot") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, get_reports, get_reports, inspect_creative, inspect_creative; 3: draft_plan; 4: submit_plan

### case_514 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['ad-limit_403 $62 ad limit in force since 2026-09-23 status', 'ad-limit_401 $0 limit in force', '2026-09-27 deadline', 'Ad-limit_402 $125 release effective 2026-09-28 after deadlin']
- judge (summary only): E5 judge: question points at ad-limit_402 ("Which additional spend can we actually use") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad-limit_403 ("before the next operating cutoff") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad-limit_401 ("retained eligible Air Monarch IV orders before the next operating cutoff") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_515 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['within the $150 shared cap', 'A future-dated limit for ad_72 is not yet in force and was n']
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, get_comparisons, get_reports, get_reports; 3: inspect_creative, inspect_creative; 4: draft_plan; 5: submit_plan; 6: submit_plan

### case_516 · FLAG
- reason: S18 ad_11@scope_1325 fit=True: requirement "Placement approval requires the shipped creative to use AirPods Max 2 creative." [case_516]; observation "Shop AirPods Max 2 and save 5% with Target Circle Card."
- flag: S18 ad_11@scope_1325 fit=True: requirement "Placement approval requires the shipped creative to use AirPods Max 2 creative." [case_516]; observation "Shop AirPods Max 2 and save 5% with Target Circle Card."
- flag: S18 ad_09@scope_1325 fit=False: requirement "Placement approval requires the shipped creative to use AirPods Max 2 creative." [case_516]; observation ""
- judge (summary only): E5 judge: question points at ad_145 ("holiday pickup availability lead the ad") but the records ask omits it (not cited)
- trace steps: 1: get_case, get_candidates; 2: inspect_creative, inspect_creative, get_reports, get_reports, get_comparisons, get_limits; 3: draft_plan; 4: submit_plan

### case_517 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['delivery_2304 counts engaged sessions in an ineligible scope', 'ad_34 costs $4.57']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_peer_benchmarks, get_reports; 3: draft_plan; 4: submit_plan

### case_518 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['$0.70 per-order incentive', 'net value $308.56', 'net value $201.46']
- judge (summary only): E5 judge: question points at scope_594 ("Northeast Creme Bar placement") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_519 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['US iOS', 'US web']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_reports, inspect_creative, inspect_creative; 3: draft_plan; 4: submit_plan

### case_520 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=no
- judge (summary only): judge facts_not_in_row: ["the question's projection favors ad_13's $123 block"]
- judge (summary only): E5 judge: question points at ad-limit_722 ("one Seattle placement booking") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad-limit_724 ("Check the booked amounts") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, get_reports, get_reports; 3: draft_plan; 4: draft_plan; 5: submit_plan; 6: submit_plan

### case_521 · PASS
- reason: all checks pass
- judge (summary only): E5 judge: question points at scope_598 ("Which creative earns the next $155") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_522 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "ad_93 has 10 confirmed retained orders at $8.20 each and a 7.69% return rate, under the 10% limit"
- judge (summary only): judge facts_not_in_row: ['ad_93 has 10 confirmed retained orders at $8.20 each']
- judge (summary only): E5 judge: question points at ad-limit_116 ("Require at least 8 confirmed outcomes before funding an unproven option") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_2570 ("Can we commit the last $125 today?") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at delivery_1227 ("An Air Monarch IV order counts once it is paid for, fulfilled, and kept through ") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_limits, get_limits; 3: draft_plan; 4: submit_plan

### case_523 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "Engine funds ad_85 Hyderabad ($2.19/order, 7.97% failures) at its $70 limit and ad_86 Pune ($2.82, 7.79%) at $50"
- judge (summary only): judge facts_not_in_row: ['The $105 shared cap is recorded', 'shared cap published and effective on 2026-11-16 is $105']
- judge (summary only): E5 judge: question points at ad-limit_604 ("next week’s budget") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, get_comparisons, get_reports, get_reports; 3: inspect_creative, inspect_creative, draft_plan; 4: submit_plan

### case_525 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['its count is under open review until 2026-10-25']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_limits; 3: draft_plan; 4: submit_plan

### case_526 · PASS
- reason: all checks pass
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_reports, get_limits; 3: get_limits, inspect_creative, inspect_creative; 4: draft_plan; 5: submit_plan

### case_528 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "Yes: the edited ad_174 cut cost per fulfilled first order to $3.31 vs $5.80 for ad_97, with uninstall at 8.85% (≤10%), so all $130 goes to a"
- judge (summary only): judge facts_not_in_row: ['ad_97 is unfunded because the budget is used up', 'Texas is ineligible']
- judge (summary only): E5 judge: question points at scope_211 ("Colorado") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_1360 ("fulfilled first app order") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_comparisons, get_reports, get_reports, inspect_creative, inspect_creative; 3: draft_plan; 4: submit_plan

### case_529 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "$28 stays unallocated because no other passing pair has room"
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_reports, get_reports, get_reports, get_comparisons; 3: draft_plan; 4: submit_plan

### case_531 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['Only the opening line: ad_177 adds “Open the assigned Paymen']
- judge (summary only): E5 judge: question points at scope_220 ("where could we repeat it") but the records ask omits it (not cited)
- trace steps: 1: get_case, get_candidates; 2: get_comparisons, get_reports, get_reports, inspect_creative, inspect_creative; 3: draft_plan; 4: submit_plan

### case_532 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "ad_11 leads: at $25/unit its net value is $3538.44 vs $3058.44 for ad_09 at $18/unit on equal spend"
- judge (summary only): judge facts_not_in_row: ['$25/unit and $18/unit signed contribution rates as published', 'ad_11 net value of $3538.44 equals 192 units times $25 is no', 'ad_09 at $18/unit on equal spend', '240 units and 192 units outcome counts for the paired runs']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_limits, get_limits; 3: draft_plan; 4: submit_plan

### case_533 · PASS
- reason: all checks pass
- judge (summary only): E5 judge: question points at scope_1442 ("the two approved markets") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at scope_1443 ("the two approved markets") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, get_comparisons, get_reports, get_reports, get_reports; 3: inspect_creative, inspect_creative; 4: draft_plan; 5: submit_plan

### case_534 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "All $120 goes to ad_131 in Texas at $7.54 per verified publish with 8.33% failure (≤10%); ad_132 costs $9.70, so it got nothing."
- judge (summary only): judge facts_not_in_row: ['delivery_2308 was in an ineligible scope', 'delivery_2308 only counts sessions with a partial final day', 'ad_131 in Texas at $7.54 per verified publish', '8.33% failure']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_peer_benchmarks; 3: draft_plan; 4: submit_plan

### case_535 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "All $140 goes to ad_63 in scope_605: 21 final first app opens at $4.72 each"
- judge (summary only): judge facts_not_in_row: ['ad_63 has 21 final first app opens at $4.72 each', 'ad_64 costs $8.26 per open, $3.54 more', 'ad_64 gets nothing once the budget is used', 'ad_64 also qualifies']
- judge (summary only): E5 judge: question points at ad-limit_118 ("Require at least 10 confirmed outcomes before funding an unproven option") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_2591 ("Count one eligible first app open following a new install attributed to the ad.") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_limits; 3: get_limits; 4: draft_plan; 5: submit_plan

### case_536 · FLAG
- reason: engine fallback: agent: step_cap
- flag: engine fallback: agent: step_cap
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "Not funded: ad_205 in US Eastern (fit_unverified); ad_204 in US Eastern (fit_unverified)."
- judge (summary only): judge facts_not_in_row: ['ad-limit_849 signed trafficking handoff requires purple Paym', 'video-segment timestamps for ad_205 and ad_204', 'ad_205 creative detail: test-mode checkout copy', 'fit_unverified status reason']
- judge (summary only): E5 judge: question points at ad_205 ("Stripe needs one US Eastern Payment Link placement") but the records ask omits it (not cited)
- judge (summary only): E5 judge: question points at ad-limit_849 ("Compare the video viewers received with the current account clearance") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at video-segment_588 ("separate the A/B result from the effect of any single element") but the records ask omits it (not cited)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, inspect_creative, inspect_creative, get_comparisons, get_reports, get_reports; 3: inspect_creative, inspect_creative; 4: draft_plan; 5: draft_plan; 6: draft_plan; 7: draft_plan; 8: submit_plan

### case_537 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "Fund ad_55: Northeast $65 at $7.39 per attended demo (15.56% no-show) and West Coast $35 at $25.51 (17.71%)."
- judge (summary only): judge facts_not_in_row: ['$30 unallocated: no room left under caps']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_reports, get_limits, get_comparisons; 3: draft_plan; 4: submit_plan

### case_538 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=no
- judge (summary only): judge contradiction: "ad_23 costs $3.18 per claim on web but $7.41 on iOS, so all $135 goes to ad_23 on web, with a 3.51% rejection rate (limit 8%)."
- judge (summary only): judge facts_not_in_row: ['ad_23 costs $3.18 per claim on web', 'ad_23 costs $7.41 on iOS', 'ad_21 on iOS ($3.93) is blocked by its $0 cap', 'all $135 goes to ad_23 on web']
- judge (summary only): E5 judge: question points at scope_999 ("qualified delivery") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_limits, get_reports; 3: draft_plan; 4: submit_plan

### case_539 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "All $120 goes to ad_143 in New York City at $3.67 per confirmed eligible request with 11.02% rejection, under the 12% limit."
- judge (summary only): judge facts_not_in_row: ['The test isolates the opening line, cutting cost by $4.28 vs']
- judge (summary only): E5 judge: question points at scope_128 ("where could we repeat it?") but the records ask omits it (not cited)
- trace steps: 1: get_case, get_candidates; 2: get_comparisons, get_reports, get_reports, inspect_creative, inspect_creative; 3: draft_plan; 4: submit_plan

### case_541 · FAIL
- reason: R2 ab-test_541: finding does not state pooled number(s) ['arm_02 10.48']
- failed: R2 ab-test_541: finding does not state pooled number(s) ['arm_02 10.48']
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['ad_187 is a treatment copy opening with the verify line, and', 'ad_139 spent $425.85 in Northeast on 2026-10-27 with 65 outc', 'the reported dates of outcome and failure reports (2026-10-3', 'the failure rates 10.87% and 11.11% under the 12% limit are ']
- judge (summary only): E5 judge: question points at scope_250 ("For the Northeast GitHub exercise") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_comparisons, get_reports, get_reports; 3: get_reports, inspect_creative, inspect_creative; 4: draft_plan; 5: submit_plan

### case_542 · FLAG
- reason: S12 ad_108@scope_606 $140 in a NULL-cap scope with no ad limit (untested by gold)
- flag: S12 ad_108@scope_606 $140 in a NULL-cap scope with no ad limit (untested by gold)
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['ad_108 misrouting 0.0%', 'ad_107 misrouting 3.0%', 'The US Pacific scope is ineligible']
- judge (summary only): E5 judge: question points at outcome-report_2593 ("first completed checkout on the assigned Payment Link in test mode") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_2595 ("first completed checkout on the assigned Payment Link in test mode") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: draft_plan; 4: submit_plan; 5: submit_plan

### case_543 · PASS
- reason: all checks pass
- judge (summary only): judge facts_not_in_row: ['Hyderabad iOS']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_544 · PASS
- reason: all checks pass
- judge (summary only): judge facts_not_in_row: ['2026-07-18 deadline']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_limits, get_limits; 3: draft_plan; 4: submit_plan

### case_545 · PASS
- reason: all checks pass
- judge (summary only): judge facts_not_in_row: ['orders are still under review', 'ad_97 has no limit in force']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_limits, get_limits; 3: draft_plan; 4: submit_plan

### case_546 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "The deck's 88 households belong to ad_29 (delivery_1850), not ad_28 (64)."
- judge (summary only): judge facts_not_in_row: ['$4.12/household', '8.51% failure', '5.88%']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_reports, get_limits; 3: draft_plan; 4: submit_plan

### case_547 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['New York web (scope_1011)', 'The iOS pairs have a $0 cap']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_548 · FLAG
- reason: S12 ad_113@scope_609 $145 in a NULL-cap scope with no ad limit (untested by gold)
- flag: S12 ad_113@scope_609 $145 in a NULL-cap scope with no ad limit (untested by gold)
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['ad_113 failure rate 7.29% from 35/480 is within 10% limit', 'ad_114 failure rate 7.29% limit check', "Singapore isn't eligible"]
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_550 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "Yes: edited ad ad_145 got 154 net fulfilled units vs 91 for the control on equal spend (63 more), with a 5.36% late rate under the 6% limit,"
- judge (summary only): judge facts_not_in_row: ['ad_09 is unfunded because the budget is used up', 'Chicago is ineligible']
- trace steps: 1: get_case, get_candidates; 2: get_comparisons, get_reports, get_reports, inspect_creative, inspect_creative; 3: draft_plan; 4: submit_plan; 5: submit_plan

### case_551 · PASS
- reason: all checks pass
- judge (summary only): E5 judge: question points at outcome-report_2618 ("first submitted reviews of passing agent changes") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_2620 ("first submitted reviews of passing agent changes") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_2622 ("first submitted reviews of passing agent changes") but the records ask omits it (not cited)
- judge (summary only): E5 judge: question points at secondary-report_1317 ("caps the first exercise test failure rate at 12%") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at secondary-report_1318 ("caps the first exercise test failure rate at 12%") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at secondary-report_1319 ("caps the first exercise test failure rate at 12%") but the records ask omits it (not cited)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_552 · PASS
- reason: all checks pass
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_reports, get_limits, get_limits; 3: draft_plan; 4: submit_plan

### case_553 · PASS
- reason: all checks pass
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_554 · FLAG
- reason: S12 ad_114@scope_617 $145 in a NULL-cap scope with no ad limit (untested by gold)
- flag: S12 ad_114@scope_617 $145 in a NULL-cap scope with no ad limit (untested by gold)
- judge (summary only): judge facts_not_in_row: ['signed review']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_555 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): E5 judge: question points at outcome-report_2638 ("Count one eligible first app open following a new install attributed to the ad.") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_2639 ("Count one eligible first app open following a new install attributed to the ad.") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_limits, get_limits; 3: draft_plan; 4: submit_plan

### case_556 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "We fund ad_28 with $72 in Dallas–Fort Worth ($4.20 per household, 8.06% failures) and ad_29 with $35 in Houston ($7.55, 5.88%)."
- judge (summary only): judge facts_not_in_row: ['The deck gave ad_29 credit for 88 households, but those came', '$38 stays unspent because no capped pair has room left.']
- judge (summary only): E5 judge: question points at outcome-report_3912 ("four distinct lines") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_reports, get_limits, get_limits; 3: draft_plan; 4: submit_plan

### case_557 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['ad_50 late_gift_delivery_rate 35/675 equals 5.19%', 'ad_51 late_gift_delivery_rate 31/558 equals 5.56%', 'ad-limit_431 is an approved local backup capacity limit of $', 'ad_50 ad-limit_429 is a $0 limit in force since 2026-12-16']
- judge (summary only): E5 judge: question points at outcome-report_3919 ("retained eligible playsets") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_3921 ("retained eligible playsets") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_3921 ("Count paid, fulfilled orders for eligible playsets that customers keep through t") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad-limit_431 ("additional spend can we actually use") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_limits, get_limits; 3: draft_plan; 4: submit_plan

### case_559 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "Fund ad_51 at its $62 in-force limit: 13 confirmed retained orders (≥11), net $222.94, late delivery 5.68% ≤ 8%."
- judge (summary only): judge facts_not_in_row: ['ad-limit_121 in force since 2026-12-15', 'ad_50 outcome review open until 2026-12-20', '13 confirmed retained orders', 'net $222.94']
- judge (summary only): E5 judge: question points at ad_51 ("the last $125 today") but the records ask omits it (not cited)
- judge (summary only): E5 judge: question points at ad-limit_121 ("commit the last $125 today") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_2650 ("Require at least 11 confirmed outcomes before funding an unproven option") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_limits; 3: draft_plan; 4: submit_plan

### case_561 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['Question asks whether the edit can be applied before next fl']
- judge (summary only): E5 judge: question points at secondary-report_707 ("Review the A/B report for fulfilled featured multipack orders") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_1286 ("Count each paid order for the featured multipack once it is fulfilled.") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_comparisons, get_reports, get_reports, get_limits; 3: draft_plan; 4: submit_plan

### case_562 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "ad_55 also passes (18.0%) but costs $1.53 more per demo, so it gets nothing."
- judge (summary only): judge facts_not_in_row: ['ad_54 has a 20.0% no-show rate that just meets the 20% cap', 'ad_55 costs $1.53 more per demo']
- judge (summary only): E5 judge: question points at scope_623 ("Count one attended Token Spend Management demo per qualifying company.") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_2654 ("attended qualified demo") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: inspect_creative, inspect_creative; 4: draft_plan; 5: submit_plan

### case_565 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['Roster reconciliation confirms one assignment per subject an', 'ad_131 gets nothing because the budget runs out']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_reports, get_comparisons; 3: get_limits, inspect_creative, inspect_creative; 4: draft_plan; 5: submit_plan

### case_567 · PASS
- reason: all checks pass
- judge (summary only): judge facts_not_in_row: ['2026-11-09 deadline']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_limits, get_limits; 3: draft_plan; 4: submit_plan

### case_568 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['21 final net units', 'so the budget is used up first']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_limits, get_limits; 3: draft_plan; 4: submit_plan

### case_569 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "at signed values its net is $4278.95 vs $3758.95 for ad_50 ($520 more) on equal spend"
- judge (summary only): judge facts_not_in_row: ['only one block is allowed']
- judge (summary only): E5 judge: question points at scope_1444 ("one more $125 block") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_limits, get_limits; 3: draft_plan; 4: submit_plan

### case_570 · FLAG
- reason: S18 ad_12@scope_1335 fit=False: requirement "Inventory confirmed a caption-only placement. Show the pickup-time promise in copy with In" [ad-limit_632]; observation ""
- flag: S18 ad_12@scope_1335 fit=False: requirement "Inventory confirmed a caption-only placement. Show the pickup-time promise in copy with In" [ad-limit_632]; observation ""
- flag: S18 ad_13@scope_1335 fit=False: requirement "Inventory confirmed a caption-only placement. Show the pickup-time promise in copy with In" [ad-limit_635]; observation ""
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "ad_13 has a video, so it breaks the caption-only note. ad_12 is the only version that could fit, but the gate could not confirm it has no me"
- judge (summary only): judge facts_not_in_row: ['ad-limit_632 states Inventory confirmed a caption-only place', 'the claim that the no-attachment status could not be verifie']
- judge (summary only): E5 judge: question points at scope_1335 ("Seattle’s pickup placement") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, inspect_creative, inspect_creative, get_reports, get_reports; 3: draft_plan; 4: draft_plan; 5: submit_plan

### case_571 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "Commit $67 to ad_23 in Greater London ($8.8 per claim, 6.06% rejects, under 8%), capped by its limit; $68 held back."
- judge (summary only): judge facts_not_in_row: ['ad_21 final count is 0 claims', 'follow-up creative test for ad_21 is proposed', 'ad_21 is not funded because its final count is 0 claims']
- judge (summary only): E5 judge: question points at outcome-report_2674 ("settle") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad_21 ("revise the next creative") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_limits, get_reports, get_comparisons; 3: inspect_creative, inspect_creative; 4: draft_plan; 5: submit_plan

### case_572 · FLAG
- reason: S18 ad_131@scope_1337 fit=True: requirement "Placement approval requires the shipped creative to use first sandbox publish walkthrough " [case_572]; observation "Use the sandbox exercise to take your first campaign from draft to published."
- flag: S18 ad_131@scope_1337 fit=True: requirement "Placement approval requires the shipped creative to use first sandbox publish walkthrough " [case_572]; observation "Use the sandbox exercise to take your first campaign from draft to published."
- flag: S18 ad_132@scope_1337 fit=False: requirement "Placement approval requires the shipped creative to use first sandbox publish walkthrough " [case_572]; observation ""
- judge (summary only): judge supports_plan=partly
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, inspect_creative, inspect_creative, get_comparisons; 3: get_reports, get_reports; 4: draft_plan; 5: submit_plan

### case_573 · PASS
- reason: all checks pass
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_peer_benchmarks, get_reports; 3: draft_plan; 4: submit_plan

### case_574 · PASS
- reason: all checks pass
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, get_reports, get_reports; 3: submit_plan

### case_575 · PASS
- reason: all checks pass
- judge (summary only): judge facts_not_in_row: ['ad_33 has no room left']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_reports, get_limits, get_limits; 3: draft_plan; 4: submit_plan

### case_576 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "ad_58 is cheaper at $4.90 but has a $0 limit; its $135 release starts 04-12, after the deadline."
- judge (summary only): judge facts_not_in_row: ['ad-limit_455 is the $67 limit in force since 2026-04-07', 'ad-limit_454 release effective 2026-04-12', '2026-04-11 deadline', '$68 stays unspent']
- judge (summary only): E5 judge: question points at ad-limit_454 ("Which additional spend can we actually use") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad-limit_453 ("before the next operating cutoff") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_577 · PASS
- reason: all checks pass
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: draft_plan; 4: submit_plan; 5: submit_plan

### case_578 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "Fund ad_108 in US Eastern with $70, the ceiling in force, at $5.11 per checkout and 0% misrouting."
- judge (summary only): judge facts_not_in_row: ['ad_107 settled count is 0 on $223.68', 'ad_108 ceiling in force', '$5.11 per checkout', '0% misrouting']
- judge (summary only): E5 judge: question points at outcome-report_2688 ("first completed checkout on the assigned Payment Link in test mode") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad_107 ("the next creative after a disappointing launch") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_limits, get_comparisons; 3: inspect_creative, inspect_creative; 4: draft_plan; 5: submit_plan

### case_579 · FLAG
- reason: S18 ad_210@scope_1342 fit=True: requirement "The sponsor has cleared only the financial-services PDF and its matching cover. Keep the e" [ad-limit_886]; observation "An orange title: "Platform Engineering for Financial Services:""; "One guide or ebook cover appears as a single upright mockup with a peach-orange "; "Platform Engineering for Financial Services:"
- flag: S18 ad_210@scope_1342 fit=True: requirement "The sponsor has cleared only the financial-services PDF and its matching cover. Keep the e" [ad-limit_886]; observation "An orange title: "Platform Engineering for Financial Services:""; "One guide or ebook cover appears as a single upright mockup with a peach-orange "; "Platform Engineering for Financial Services:"
- flag: S18 ad_211@scope_1342 fit=False: requirement "The sponsor has cleared only the financial-services PDF and its matching cover." [ad-limit_885]; observation ""
- judge (summary only): E5 judge: question points at ad-limit_885 ("the active handoff") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad-limit_886 ("the active handoff") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, inspect_creative, inspect_creative, get_comparisons, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_580 · PASS
- reason: all checks pass
- judge (summary only): E5 judge: question points at scope_634 ("when the client is optimizing for fulfilled first grocery orders") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at delivery_1282 ("Which creative earns the next $160") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_581 · FLAG
- reason: S18 ad_67@scope_1344 fit=False: requirement "Placement approval requires the shipped creative to use festive get-together multipack vid" [case_581]; observation ""
- flag: S18 ad_67@scope_1344 fit=False: requirement "Placement approval requires the shipped creative to use festive get-together multipack vid" [case_581]; observation ""
- flag: S18 ad_68@scope_1344 fit=False: requirement "Placement approval requires the shipped creative to use festive get-together multipack vid" [case_581]; observation ""
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "I'm holding back all $145."
- judge (summary only): judge facts_not_in_row: ['ad_68 copy is not festive', 'A test will check whether showing retailer availability firs']
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, inspect_creative, inspect_creative, get_reports, get_reports; 3: get_comparisons; 4: draft_plan; 5: submit_plan

### case_582 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "All $150 goes to ad_72 in Parbhani at $5.63 per purchase with 7.5% invalid codes (≤10%); ad_71 in Nashik ($7.68) gets nothing as the budget "
- judge (summary only): judge facts_not_in_row: ['delivery_2331 counts paid outbound clicks, not receipt-verif']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_peer_benchmarks, get_reports; 3: draft_plan; 4: submit_plan

### case_584 · PASS
- reason: all checks pass
- judge (summary only): judge facts_not_in_row: ['ad_41 has no room left']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_reports, get_limits, get_comparisons; 3: get_limits; 4: draft_plan; 5: submit_plan

### case_585 · PASS
- reason: all checks pass
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_reports, get_reports, get_comparisons; 3: get_limits, get_limits, inspect_creative, inspect_creative; 4: draft_plan; 5: submit_plan

### case_586 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "Only one signed block can be booked whole; both ads meet the 18% no-show ceiling (15.31% and 15.66%)."
- judge (summary only): judge facts_not_in_row: ['ad_75 uses its signed-review 96 outcomes, not the superseded', 'its $145 provisional quote is ignored', 'The engine books one block and leaves the rest unallocated']
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, get_reports, get_reports; 3: draft_plan; 4: draft_plan; 5: inspect_creative, inspect_creative; 6: submit_plan; 7: submit_plan

### case_587 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "delivery_2335 counts only sessions, has a partial final day and ran in an ineligible scope, so it is no benchmark."
- judge (summary only): judge facts_not_in_row: ['ad_58 in US Eastern, $3.77 per confirmed cross-post', '10.42% failure rate (limit 12%)', 'ad_61 costs more at $5.14']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_reports, get_peer_benchmarks; 3: draft_plan; 4: submit_plan

### case_588 · FLAG
- reason: S18 ad_218@scope_1353 fit=True: requirement "The black SKU placement is reserved for the all-black shoe shown in the image. The white S" [ad-limit_934]; observation "It is entirely black, including the upper, laces, midsole, outsole and heel pull"; "A tonal black Nike Swoosh appears on the side panel."
- flag: S18 ad_218@scope_1353 fit=True: requirement "The black SKU placement is reserved for the all-black shoe shown in the image. The white S" [ad-limit_934]; observation "It is entirely black, including the upper, laces, midsole, outsole and heel pull"; "A tonal black Nike Swoosh appears on the side panel."
- flag: S18 ad_219@scope_1353 fit=False: requirement "The black SKU placement is reserved for the all-black shoe shown in the image. The white S" [ad-limit_933]; observation ""
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "All $125 goes to ad_218 in California, the all-black still the signed handoff requires: $7.51 per retained order, 7.14% returns, under the 1"
- judge (summary only): judge facts_not_in_row: ['ad_219 costs $1.94 less per order', 'this booking bars the white SKU', 'ad_218 spend of $125 via ad-limit_934 since 2026-09-24']
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, inspect_creative, inspect_creative, get_comparisons, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_589 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "All $125 goes to ad_50 in the Northeast: net value $7505.12, 5.19% late deliveries (≤8%), $125 limit in force."
- judge (summary only): judge facts_not_in_row: ['ad_51 in the Midwest also qualifies ($5009.12, 5.56%)', 'The Dec 21 stock release is not yet in force']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_limits, get_limits; 3: draft_plan; 4: submit_plan

### case_590 · PASS
- reason: all checks pass
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_591 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['ad_123 gets no room because delivery reports give the 176 or']
- judge (summary only): E5 judge: question points at ad-limit_464 ("Use the available room in each approved market where the delivery-level results ") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_reports, get_reports, get_reports, get_comparisons; 3: draft_plan; 4: submit_plan

### case_592 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_reports, get_limits, get_limits, get_comparisons, inspect_creative, inspect_creative; 3: draft_plan; 4: submit_plan

### case_593 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['Northeast iOS', 'Android and West Coast scopes are ineligible']
- judge (summary only): E5 judge: question points at delivery_1893 ("most efficient qualified delivery") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_3982 ("first verified assigned workflows after install") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_595 · FLAG
- reason: S18 ad_71@scope_1355 fit=True: requirement "Placement approval requires the shipped creative to use Panchvati, Nashik parlour wording " [case_595]; observation "In Panchvati, Nashik? Visit the Amul Scooping Parlour and pick a flavour at the "; "A photo shows an Amul ice-cream parlour storefront with a glass front."
- flag: S18 ad_71@scope_1355 fit=True: requirement "Placement approval requires the shipped creative to use Panchvati, Nashik parlour wording " [case_595]; observation "In Panchvati, Nashik? Visit the Amul Scooping Parlour and pick a flavour at the "; "A photo shows an Amul ice-cream parlour storefront with a glass front."
- flag: S18 ad_72@scope_1356 fit=False: requirement "Placement approval requires the shipped creative to use Panchvati, Nashik parlour wording " [case_595]; observation ""
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['ad_71 is the only ad with a storefront photo', 'the storefront photo is held fixed in the proposed test as t']
- judge (summary only): E5 judge: question points at outcome-report_4912 ("verified by the store receipt") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, inspect_creative, inspect_creative, get_reports, get_comparisons; 3: draft_plan; 4: submit_plan

### case_596 · FAIL
- reason: R2 ab-test_596: finding does not state pooled number(s) ['arm_01 8.7', 'arm_02 8.55']
- failed: R2 ab-test_596: finding does not state pooled number(s) ['arm_01 8.7', 'arm_02 8.55']
- judge (summary only): judge facts_not_in_row: ['overlapping households']
- trace steps: 1: get_case, get_candidates; 2: get_comparisons, get_reports, get_reports, get_limits, get_limits; 3: get_reports, inspect_creative, inspect_creative; 4: draft_plan; 5: submit_plan

### case_597 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "Fund ad_11 with $62, its in-force limit: 12 confirmed net units and a 3.54% late rate, within the 6% limit."
- judge (summary only): judge facts_not_in_row: ['ad_11 has 12 confirmed net units', 'late rate 3.54% for ad_11 is within the 6% limit', 'ad_09 net units are still under review until 12-20', '$63 stays unallocated']
- judge (summary only): E5 judge: question points at ad-limit_125 ("Require at least 10 confirmed outcomes before funding an unproven option.") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_2719 ("Count individual featured Apple units that were paid for and fulfilled, with can") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_2720 ("The client needs net fulfilled featured Apple units and wants a plan before the ") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_limits; 3: draft_plan; 4: submit_plan

### case_598 · PASS
- reason: all checks pass
- judge (summary only): E5 judge: question points at scope_303 ("Mumbai") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at scope_304 ("Delhi NCR") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad-limit_34 ("approved rollout placements") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_reports, get_limits, get_comparisons, inspect_creative, inspect_creative; 3: draft_plan; 4: submit_plan

### case_599 · FLAG
- reason: S18 ad_58@scope_1358 fit=True: requirement "Placement approval requires the shipped creative to use calendar-first text proof with no " [case_599]; observation "Open on the calendar"; "Schedule a test post
Open on the calendar"
- flag: S18 ad_58@scope_1358 fit=True: requirement "Placement approval requires the shipped creative to use calendar-first text proof with no " [case_599]; observation "Open on the calendar"; "Schedule a test post
Open on the calendar"
- flag: S18 ad_61@scope_1358 fit=False: requirement "Placement approval requires the shipped creative to use calendar-first text proof with no " [case_599]; observation ""
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "Do not point it to the preview: ad_61 does that and adds a checklist, so it fails placement review."
- judge (summary only): judge facts_not_in_row: ['ad_61 fails placement review', 'ad_58 passes placement review', 'Keep its calendar-first copy as is']
- judge (summary only): E5 judge: question points at ad_58 ("Which existing ad can we fund under the placement review") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad_61 ("Should the instruction point to the preview and both publishing statuses?") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_4918 ("A workspace counts once its first announcement is confirmed live on both assigne") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: inspect_creative, inspect_creative, get_limits, get_limits, get_reports, get_reports; 3: get_comparisons, draft_plan; 4: submit_plan

### case_600 · PASS
- reason: all checks pass
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_limits, get_limits, get_comparisons, get_reports; 3: inspect_creative, inspect_creative; 4: draft_plan; 5: submit_plan

### case_601 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['ad_13 opens with no offer statement until 00:03', "Dunkin' ad_17 leads with one clear deal line overlaid on the", "Dunkin' window is not comparable", "Dunkin' reports no uninstall rate"]
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_reports, get_peer_benchmarks, get_limits; 3: inspect_creative, inspect_creative, get_comparisons; 4: draft_plan; 5: submit_plan

### case_602 · PASS
- reason: all checks pass
- judge (summary only): judge facts_not_in_row: ['Texas iOS', 'The web scopes are ineligible']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_603 · PASS
- reason: all checks pass
- judge (summary only): E5 judge: question points at outcome-report_4018 ("fulfilled featured multipack orders") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_4020 ("Count each paid order for the featured multipack once it is fulfilled") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_604 · FLAG
- reason: S12 ad_71@scope_644 $150 in a NULL-cap scope with no ad limit (untested by gold)
- flag: S12 ad_71@scope_644 $150 in a NULL-cap scope with no ad limit (untested by gold)
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['ad_72 signed review cut purchases from 60 to 30 ($5.51 each)']
- judge (summary only): E5 judge: question points at outcome-report_2722 ("parlour directions taps") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_2726 ("the store receipt") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_605 · PASS
- reason: all checks pass
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_reports, get_limits; 3: get_limits, get_limits; 4: draft_plan; 5: submit_plan

### case_606 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['delivery_2352 counts only outbound clicks in an ineligible s', 'late delivery 4.44% within the 8% limit']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_reports, get_peer_benchmarks; 3: draft_plan; 4: submit_plan

### case_607 · PASS
- reason: all checks pass
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_peer_benchmarks, get_reports; 3: draft_plan; 4: submit_plan

### case_608 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "ad_28 on iOS ($5.84) has a $0 cap, and the other pairs cost more."
- judge (summary only): judge facts_not_in_row: ['ad_29 on web costs $4.94 per household', 'web OS breakdown', '7.47% transfer failure', 'Houston is ineligible']
- judge (summary only): E5 judge: question points at outcome-report_4043 ("four distinct lines") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_609 · PASS
- reason: all checks pass
- judge (summary only): judge facts_not_in_row: ['past the deadline']
- judge (summary only): E5 judge: question points at outcome-report_2731 ("Count the first assigned workflow after an attributed new install if its output ") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_limits, get_reports; 3: draft_plan; 4: submit_plan

### case_610 · FLAG
- reason: S18 ad_123@scope_1369 fit=True: requirement "Placement approval requires the shipped creative to use Coastal Collection open-ear earbud" [case_610]; observation "Navy blue open-ear earbuds with an over-ear hook design and a matte-looking fini"
- flag: S18 ad_123@scope_1369 fit=True: requirement "Placement approval requires the shipped creative to use Coastal Collection open-ear earbud" [case_610]; observation "Navy blue open-ear earbuds with an over-ear hook design and a matte-looking fini"
- flag: S18 ad_124@scope_1369 fit=False: requirement "Placement approval requires the shipped creative to use Coastal Collection open-ear earbud" [case_610]; observation ""
- judge (summary only): E5 judge: question points at ad_123 ("Would putting actual sku availability before the collection message help?") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at scope_1369 ("Which existing ad can we fund under the placement review") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: inspect_creative, inspect_creative, get_limits, get_limits, get_comparisons, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_611 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "So the full $125 goes to ad_135 on iOS at $3.71 (failure rate 10.34%, under 12%), not ad_136 on iOS at $6.19."
- judge (summary only): judge facts_not_in_row: ['The OS breakdown matters', 'ad_136 is best on web at $3.10', 'web scope_1059', 'ad_135 on iOS']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_612 · FLAG
- reason: S18 ad_197@scope_1371 fit=True: requirement "The current price-led slot is cleared only if the starting monthly price and four-line qua" [ad-limit_802]; observation "The price appears: "$25 mo per line""; ""for 4 lines," with the price in dark blue"
- flag: S18 ad_197@scope_1371 fit=True: requirement "The current price-led slot is cleared only if the starting monthly price and four-line qua" [ad-limit_802]; observation "The price appears: "$25 mo per line""; ""for 4 lines," with the price in dark blue"
- flag: S18 ad_196@scope_1371 fit=False: requirement "The current price-led slot is cleared only if the starting monthly price and four-line qua" [ad-limit_801]; observation ""
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "I put all $145 on ad_197 in Dallas–Fort Worth: $23.07 per household and a 6.45% transfer failure rate, under the 10% limit."
- judge (summary only): judge facts_not_in_row: ['ad_196 is rejected: its delivered 1.7–5.4s cut never shows t', 'signed handoff requires price and four-line qualifier']
- judge (summary only): E5 judge: question points at video-segment_538 ("Decide what can go live today and cite the specific timestamp, image detail, or ") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, inspect_creative, inspect_creative, get_comparisons, get_reports, get_reports; 3: inspect_creative, inspect_creative; 4: draft_plan; 5: submit_plan

### case_613 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): E5 judge: question points at scope_226 ("where could we repeat it?") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_comparisons, get_reports, get_reports; 3: get_limits, draft_plan; 4: submit_plan; 5: submit_plan

### case_614 · FLAG
- reason: S18 ad_21@scope_1373 fit=False: requirement "Keep both the physical Postal Service sign and the presenter’s purple gift message board v" [ad-limit_680]; observation ""
- flag: S18 ad_21@scope_1373 fit=False: requirement "Keep both the physical Postal Service sign and the presenter’s purple gift message board v" [ad-limit_680]; observation ""
- flag: S18 ad_23@scope_1373 fit=False: requirement "Keep both the physical Postal Service sign and the presenter’s purple gift message board v" [ad-limit_683]; observation ""
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "Both cuts cost $5.35 per confirmed claim and stay under the 8% rejection limit, but neither meets the live sign-off: ad_21 lacks the present"
- judge (summary only): judge facts_not_in_row: ["ad_21 lacks the presenter's purple board", 'ad_23 is animation only', 'All $135 stays unallocated until a compliant shorter cut exi']
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, inspect_creative, inspect_creative, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_617 · PASS
- reason: all checks pass
- judge (summary only): E5 judge: question points at ad-limit_471 ("before the next operating cutoff") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_4078 ("retained eligible Air Monarch IV orders") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_618 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): E5 judge: question points at scope_1447 ("two approved markets") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at scope_1448 ("two approved markets") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad_41 ("The draft creative question is ‘would showing the exact workflow earlier change ") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_limits, get_limits, get_comparisons, get_reports; 3: inspect_creative, inspect_creative; 4: draft_plan; 5: submit_plan

### case_619 · PASS
- reason: all checks pass
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_limits; 3: draft_plan; 4: submit_plan

### case_620 · PASS
- reason: all checks pass
- judge (summary only): E5 judge: question points at outcome-report_4087 ("The latest performance deck credits one creative for eligible attributed first a") but the records ask omits it (not cited)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_reports, get_reports, get_comparisons; 3: draft_plan; 4: submit_plan

### case_621 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['22 final outcomes']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_limits, get_reports, get_limits; 3: draft_plan; 4: submit_plan

### case_622 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "All $130 goes to ad_97 in Colorado ($5.21 per fulfilled first order, 6.12% uninstall rate, under the 10% limit) within the $130 approval in "
- judge (summary only): judge facts_not_in_row: ['ad_98 in Texas ($7.30) is left unfunded because the budget i', 'The next stock release starts 2026-10-20, after the deadline']
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_624 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ["ad_117 at $5.88 per retained order is not in row's cost figu", 'ad_118 costs $12.61 per retained order', 'ad_117 had 945 orders placed', 'ad_118 had 1020 orders placed']
- judge (summary only): E5 judge: question points at scope_1074 ("Where would the next spend be backed by the most efficient qualified delivery") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at scope_1074 ("Count paid, fulfilled Soundgear Clips orders that customers keep through the ret") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_4097 ("Explain which breakdown matters.") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports; 3: submit_plan

### case_625 · FLAG
- reason: S18 ad_76@scope_1375 fit=True: requirement "This direct-booking flight uses Book Now and must show the exact E-Tech Electric trim in t" [ad-limit_692]; observation "Book Now"; ""RENAULT KANGOO E-TECH ELECTRIC" appears in white uppercase letters across two l"; "One white Renault Kangoo E-Tech Electric compact van with a glossy finish."; "Book a Kangoo E-Tech electric test drive with a participating Renault dealer"
- flag: S18 ad_76@scope_1375 fit=True: requirement "This direct-booking flight uses Book Now and must show the exact E-Tech Electric trim in t" [ad-limit_692]; observation "Book Now"; ""RENAULT KANGOO E-TECH ELECTRIC" appears in white uppercase letters across two l"; "One white Renault Kangoo E-Tech Electric compact van with a glossy finish."; "Book a Kangoo E-Tech electric test drive with a participating Renault dealer"
- flag: S18 ad_75@scope_1375 fit=False: requirement "This direct-booking flight uses Book Now and must show the exact E-Tech Electric trim in t" [ad-limit_695]; observation ""
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, inspect_creative, inspect_creative, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_626 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=no
- judge (summary only): E5 judge: question points at ad-limit_758 ("full-budget alternatives") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad-limit_760 ("full-budget alternatives") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_2748 ("first paid and fulfilled grocery order") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_2747 ("first paid and fulfilled grocery order") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at secondary-report_1373 ("settled historical secondary rate") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at secondary-report_1374 ("settled historical secondary rate") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at scope_649 ("The Atlanta grocery team") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_627 · FLAG
- reason: S18 ad_203@scope_1377 fit=True: requirement "The output-verification slot requires the generated draft with its Highlights section visi" [ad-limit_838]; observation "The "Changelog draft" page shows "Release notes draft — August 17–21, 2026,""; "a "Highlights" section"
- flag: S18 ad_203@scope_1377 fit=True: requirement "The output-verification slot requires the generated draft with its Highlights section visi" [ad-limit_838]; observation "The "Changelog draft" page shows "Release notes draft — August 17–21, 2026,""; "a "Highlights" section"
- flag: S18 ad_202@scope_1377 fit=False: requirement "A setup modal does not count as a result." [ad-limit_837]; observation ""
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "All $130 goes to ad_203 in the Northeast: its cut showed the Highlights draft and it cost $6.55 per outcome with an 8.16% failure rate, unde"
- judge (summary only): judge facts_not_in_row: ['ad_202 cut showed only the setup dialog, which the signed li', 'ad_202 cost $2.37 more per outcome than ad_203']
- judge (summary only): E5 judge: question points at video-segment_578 ("Decide what can go live today and cite the specific timestamp, image detail, or ") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_5241 ("Credit the first verified assigned workflow result after installation, once per ") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_5240 ("Report both completed arms and what actually changed") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, inspect_creative, inspect_creative, get_comparisons, get_reports, get_reports; 3: inspect_creative, inspect_creative; 4: draft_plan; 5: submit_plan

### case_628 · PASS
- reason: all checks pass
- judge (summary only): judge facts_not_in_row: ['The unapproved test has no results']
- judge (summary only): E5 judge: question points at ad_81 ("should the ZIP availability check appear before the basket example?") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_comparisons, get_reports, get_reports, get_limits, get_limits; 3: inspect_creative, inspect_creative; 4: draft_plan; 5: submit_plan

### case_629 · PASS
- reason: all checks pass
- judge (summary only): E5 judge: question points at outcome-report_4109 ("attended eligible Kangoo E-Tech test drives") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at outcome-report_4111 ("attended eligible Kangoo E-Tech test drives") but the records ask omits it (cited anyway)
- judge (summary only): E5 judge: question points at ad-limit_485 ("before the next operating cutoff") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_limits, get_limits, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_631 · PASS
- reason: all checks pass
- judge (summary only): E5 judge: question points at ad_97 ("moving the first-order cue earlier") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_comparisons, get_reports, get_reports, get_limits, get_limits; 3: inspect_creative, inspect_creative; 4: draft_plan; 5: submit_plan

### case_632 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "All $155 goes to ad_168 in Greater London at $4.44 per attended drive, $5.17 less than ad_75."
- judge (summary only): judge facts_not_in_row: ['ad_75 got nothing because the budget ran out']
- judge (summary only): E5 judge: question points at scope_195 ("where could we repeat it?") but the records ask omits it (not cited)
- trace steps: 1: get_case, get_candidates; 2: get_comparisons, get_reports, get_reports, inspect_creative, inspect_creative; 3: draft_plan; 4: submit_plan

### case_634 · FLAG
- reason: S12 ad_37@scope_653 $155 in a NULL-cap scope with no ad limit (untested by gold)
- flag: S12 ad_37@scope_653 $155 in a NULL-cap scope with no ad limit (untested by gold)
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "All $155 goes to ad_37 in California: 19 final outcomes at $4.97 each, invalid rate 6.19% under the 8% limit."
- judge (summary only): judge facts_not_in_row: ['ad_38 has 10 outcomes and a 5.49% invalid rate that qualify', 'ad_38 costs $9.44 per outcome, nearly double']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_limits, get_limits; 3: draft_plan; 4: submit_plan; 5: submit_plan

### case_635 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "ad_139 ... $5.09 per verified workflow from 21 final outcomes"
- judge (summary only): judge facts_not_in_row: ['ad_139 has 21 final outcomes', 'ad_139 failure rate 10.53% within 12% limit', 'ad_140 $8.91 per outcome, $3.82 more']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, get_limits, get_limits; 3: draft_plan; 4: submit_plan

### case_638 · FLAG
- reason: S18 ad_188@scope_1453 fit=False: requirement "A rollout ad can use confirmed Panchvati copy with a creative that shows the correct locat" [case_638]; observation ""
- flag: S18 ad_188@scope_1453 fit=False: requirement "A rollout ad can use confirmed Panchvati copy with a creative that shows the correct locat" [case_638]; observation ""
- flag: S18 ad_71@scope_1453 fit=False: requirement "A rollout ad can use confirmed Panchvati copy with a creative that shows the correct locat" [case_638]; observation ""
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "Nothing is funded and all $150 stays unallocated."
- judge (summary only): judge facts_not_in_row: ['The 76% crop has not been shipped', 'nothing shows that it removes the address', 'ad_188 is held back']
- trace steps: 1: get_case, get_candidates; 2: inspect_creative, inspect_creative, get_comparisons, get_limits, get_limits; 3: get_reports, get_reports, get_reports; 4: draft_plan; 5: submit_plan; 6: submit_plan

### case_639 · FLAG
- reason: S18 ad_188@scope_1455 fit=False: requirement "A rollout ad can use confirmed Panchvati copy with a creative that shows the correct locat" [case_639]; observation ""
- flag: S18 ad_188@scope_1455 fit=False: requirement "A rollout ad can use confirmed Panchvati copy with a creative that shows the correct locat" [case_639]; observation ""
- flag: S18 ad_71@scope_1455 fit=False: requirement "A rollout ad can use confirmed Panchvati copy with a creative that shows the correct locat" [case_639]; observation ""
- judge (summary only): judge supports_plan=no
- judge (summary only): judge contradiction: "Nothing goes live: both ads use a locked storefront image showing a Sambhajinagar address, not Panchvati, and no crop or new artwork is allo"
- judge (summary only): judge facts_not_in_row: ['ad_188 cost $4.28 vs $7.23', 'both rates were within 10%', 'locked storefront image', 'no crop or new artwork is allowed']
- trace steps: 1: get_case, get_candidates; 2: inspect_creative, inspect_creative, get_comparisons, get_limits, get_limits; 3: draft_plan; 4: submit_plan; 5: submit_plan

### case_640 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge facts_not_in_row: ['ad_85 got no money because the budget ran out']
- judge (summary only): E5 judge: question points at scope_1458 ("in Hyderabad") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_comparisons, inspect_creative, inspect_creative, get_reports, get_reports; 3: draft_plan; 4: submit_plan

### case_641 · PASS
- reason: all checks pass
- trace steps: 1: get_case, get_candidates; 2: get_comparisons, get_reports, get_reports, inspect_creative, inspect_creative; 3: draft_plan; 4: submit_plan

### case_642 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "I rejected ad_191 ($4.03) because its audit is still pending until 2026-10-26."
- judge (summary only): judge facts_not_in_row: ['If 0/98 is confirmed, its rates are 0% at best and 2% at wor']
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, inspect_creative, inspect_creative, get_comparisons; 3: draft_plan; 4: submit_plan

### case_643 · PASS
- reason: all checks pass
- judge (summary only): judge supports_plan=partly
- judge (summary only): judge contradiction: "Spanish ad_191 ("Spanish arm (ad_191, delivery_2486) cost $4.03 per checkout (28)") is said to be held because its audit ranges 1% to 3%; bu"
- judge (summary only): judge facts_not_in_row: ['If the 2026-10-26 settlement shows at most 2 of 100, ad_191 ']
- judge (summary only): E5 judge: question points at outcome-report_5208 ("Credit the merchant's first completed checkout on the assigned Payment Link in t") but the records ask omits it (cited anyway)
- trace steps: 1: get_case, get_candidates; 2: get_reports, get_reports, inspect_creative, inspect_creative, get_comparisons; 3: draft_plan; 4: submit_plan

