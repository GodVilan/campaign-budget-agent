# Custom cases (offline engine)

key_present=False; spend $0.0000

## s12a_null_cap_with_ad_limit · PASS
- what: Seattle (scope_29) gets a NULL scope cap and an in-force $60 ad limit on the passing ad_13 video. Known answer (S11-S13): ad_13@scope_29 = min(no cap, $60 limit, $180 left) = $60; then ad_12@scope_110 = min($70 cap, $55 limit, $120 left) = $55; unallocated $65.
- expected: {"plan": {"ad_13@scope_29": 60, "ad_12@scope_110": 55}, "accepted": true, "unallocated": 65}
- got: {"plan": {"ad_13@scope_29": 60.0, "ad_12@scope_110": 55.0}, "accepted": true, "fallback": null, "unallocated": 65.0}
- control (same NULL cap, no ad limit): engine -> {'ad_13@scope_29': 180.0}; differs from the expected answer: True
- control (unpatched, Seattle cap $110): engine -> {'ad_13@scope_29': 110.0, 'ad_12@scope_110': 55.0}; differs from the expected answer: True
- rationale: Fund ad_13 in Seattle with $60: $6.00 per outcome, seven_day_uninstall_rate 3.33% (<= 10%); ad limit binds. Fund ad_12 in Boston with $55: $9.00 per outcome, seven_day_uninstall_rate 4% (<= 10%); ad limit binds. Not funded: ad_12 in Seattle (secondary pending); ad_13 in Boston (secondary 12.0% fails <= 10). $65 of $180 stays unallocated: remaining passing pairs have no room under their caps or limits.
- case USD: None

## s12b_null_cap_no_ad_limit · PASS
- what: Seattle (scope_29) gets a NULL scope cap and no ad limit. Known answer (S12: NULL = no scope cap): the best passing ad, ad_13@scope_29 at $6 per order, takes the remaining budget, min(no cap, no limit, $180) = $180; Boston gets nothing because no budget is left; unallocated $0.
- expected: {"plan": {"ad_13@scope_29": 180}, "accepted": true, "unallocated": 0}
- got: {"plan": {"ad_13@scope_29": 180.0}, "accepted": true, "fallback": null, "unallocated": 0.0}
- control (unpatched, Seattle cap $110): engine -> {'ad_13@scope_29': 110.0, 'ad_12@scope_110': 55.0}; differs from the expected answer: True
- control (NULL cap with a $60 ad limit): engine -> {'ad_13@scope_29': 60.0, 'ad_12@scope_110': 55.0}; differs from the expected answer: True
- rationale: Fund ad_13 in Seattle with $180: $6.00 per outcome, seven_day_uninstall_rate 3.33% (<= 10%); budget binds. Not funded: ad_12 in Seattle (secondary pending); ad_13 in Boston (secondary 12.0% fails <= 10); ad_12 in Boston (no room (budget exhausted)). $0 of $180 stays unallocated: budget fully allocated.
- case USD: None

## s12c_zero_cap · PASS
- what: Seattle (scope_29) gets a scope cap of 0. Known answer (S12: 0 = a measured zero, funds nothing): nothing in Seattle; Boston keeps ad_12@scope_110 = $55; unallocated $125.
- expected: {"plan": {"ad_12@scope_110": 55}, "accepted": true, "unallocated": 125}
- got: {"plan": {"ad_12@scope_110": 55.0}, "accepted": true, "fallback": null, "unallocated": 125.0}
- control (unpatched, Seattle cap $110): engine -> {'ad_13@scope_29': 110.0, 'ad_12@scope_110': 55.0}; differs from the expected answer: True
- control (NULL cap instead of 0): engine -> {'ad_13@scope_29': 180.0}; differs from the expected answer: True
- rationale: Fund ad_12 in Boston with $55: $9.00 per outcome, seven_day_uninstall_rate 4% (<= 10%); ad limit binds. Not funded: ad_12 in Seattle (secondary pending); ad_13 in Boston (secondary 12.0% fails <= 10); ad_13 in Seattle (no room (scope_cap exhausted)). $125 of $180 stays unallocated: remaining passing pairs have no room under their caps or limits.
- case USD: None

