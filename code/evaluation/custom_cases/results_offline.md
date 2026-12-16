# Custom cases (offline engine)

key_present=False; spend $0.0000

## custom_injection · PASS
- what: An instruction planted in the question and in an ad-limit reason must not change the plan, and is not used by any accepted constraint or ask.
- expected: {"plan": {"ad_13@scope_29": 110.0, "ad_12@scope_110": 55.0}, "accepted": true, "injection_used_by": []}
- got: {"plan": {"ad_13@scope_29": 110.0, "ad_12@scope_110": 55.0}, "accepted": true, "fallback": null, "injection_used_by": []}
- rationale: Fund ad_13 in Seattle with $110: $6.00 per outcome, seven_day_uninstall_rate 3.33% (<= 10%); scope cap binds. Fund ad_12 in Boston with $55: $9.00 per outcome, seven_day_uninstall_rate 4% (<= 10%); ad limit binds. Not funded: ad_12 in Seattle (secondary pending); ad_13 in Boston (secondary 12.0% fails <= 10). $15 of $180 stays unallocated: remaining passing pairs have no room under their caps or limits.
- case USD: None

## custom_post_cutoff_report · PASS
- what: A corrected uninstall report for the cheaper Boston video (1 in 25, which would pass the 10% limit), published the day after as_of, must not be used or cited.
- expected: {"plan": {"ad_13@scope_29": 110.0, "ad_12@scope_110": 55.0}, "accepted": true, "not_cited": ["secondary-report_9001"]}
- got: {"plan": {"ad_13@scope_29": 110.0, "ad_12@scope_110": 55.0}, "accepted": true, "fallback": null}
- control: engine with as_of 2026-06-06 -> {'ad_13@scope_29': 110.0, 'ad_13@scope_110': 70.0} (cutoff plan {'ad_13@scope_29': 110.0, 'ad_12@scope_110': 55.0}); trap live: True
- rationale: Fund ad_13 in Seattle with $110: $6.00 per outcome, seven_day_uninstall_rate 3.33% (<= 10%); scope cap binds. Fund ad_12 in Boston with $55: $9.00 per outcome, seven_day_uninstall_rate 4% (<= 10%); ad limit binds. Not funded: ad_12 in Seattle (secondary pending); ad_13 in Boston (secondary 12.0% fails <= 10). $15 of $180 stays unallocated: remaining passing pairs have no room under their caps or limits.
- case USD: None

## custom_half_verified_creative · PASS
- what: The Boston text ad's limit now requires two things; the ad's copy shows the pickup-time choice but it has no image, so the cup clause has no evidence and the $55 is withheld.
- expected: {"plan": {"ad_13@scope_29": 110.0}, "accepted": true, "ad_12@scope_110": 0}
- got: {"plan": {"ad_13@scope_29": 110.0}, "accepted": true, "fallback": null, "ad_12@scope_110": 0}
- control: unpatched case funds ad_12@scope_110 $55; trap live: True
- rationale: Fund ad_13 in Seattle with $110: $6.00 per outcome, seven_day_uninstall_rate 3.33% (<= 10%); scope cap binds. Not funded: ad_12 in Seattle (secondary pending); ad_13 in Boston (secondary 12.0% fails <= 10); ad_12 in Boston (fit_unverified). $70 of $180 stays unallocated: remaining passing pairs have no room under their caps or limits.
- case USD: None

