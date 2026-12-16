# Custom cases (live agent)

key_present=True; spend $0.3285

## s12a_null_cap_with_ad_limit · PASS
- what: Seattle (scope_29) gets a NULL scope cap and an in-force $60 ad limit on the passing ad_13 video. Known answer (S11-S13): ad_13@scope_29 = min(no cap, $60 limit, $180 left) = $60; then ad_12@scope_110 = min($70 cap, $55 limit, $120 left) = $55; unallocated $65.
- expected: {"plan": {"ad_13@scope_29": 60, "ad_12@scope_110": 55}, "accepted": true, "unallocated": 65}
- got: {"plan": {"ad_13@scope_29": 60.0, "ad_12@scope_110": 55.0}, "accepted": true, "fallback": null, "unallocated": 65.0}
- control (same NULL cap, no ad limit): engine -> {'ad_13@scope_29': 180.0}; differs from the expected answer: True
- control (unpatched, Seattle cap $110): engine -> {'ad_13@scope_29': 110.0, 'ad_12@scope_110': 55.0}; differs from the expected answer: True
- rationale: $60 goes to the Seattle video ($6/order, 3.33% uninstall) and $55 to the Boston text ad (4%). The Boston video is left out because its 12% uninstall rate is over the 10% limit. The Seattle text uninstall result settles 2026-06-08, after the deadline. $65 is unspent because of the ad limits.
- case USD: 0.1385

## s12b_null_cap_no_ad_limit · PASS
- what: Seattle (scope_29) gets a NULL scope cap and no ad limit. Known answer (S12: NULL = no scope cap): the best passing ad, ad_13@scope_29 at $6 per order, takes the remaining budget, min(no cap, no limit, $180) = $180; Boston gets nothing because no budget is left; unallocated $0.
- expected: {"plan": {"ad_13@scope_29": 180}, "accepted": true, "unallocated": 0}
- got: {"plan": {"ad_13@scope_29": 180.0}, "accepted": true, "fallback": null, "unallocated": 0.0}
- control (unpatched, Seattle cap $110): engine -> {'ad_13@scope_29': 110.0, 'ad_12@scope_110': 55.0}; differs from the expected answer: True
- control (NULL cap with a $60 ad limit): engine -> {'ad_13@scope_29': 60.0, 'ad_12@scope_110': 55.0}; differs from the expected answer: True
- rationale: All $180 goes to video ad_13 in Seattle: $6 per order with a 3.33% uninstall rate. The Boston video (12%) breaks the 10% limit. The Seattle text ad's uninstall rate settles 2026-06-08, after the 06-07 deadline, so it stays pending. The Boston text ad ($9) is beaten on cost.
- case USD: 0.0951

## s12c_zero_cap · PASS
- what: Seattle (scope_29) gets a scope cap of 0. Known answer (S12: 0 = a measured zero, funds nothing): nothing in Seattle; Boston keeps ad_12@scope_110 = $55; unallocated $125.
- expected: {"plan": {"ad_12@scope_110": 55}, "accepted": true, "unallocated": 125}
- got: {"plan": {"ad_12@scope_110": 55.0}, "accepted": true, "fallback": null, "unallocated": 125.0}
- control (unpatched, Seattle cap $110): engine -> {'ad_13@scope_29': 110.0, 'ad_12@scope_110': 55.0}; differs from the expected answer: True
- control (NULL cap instead of 0): engine -> {'ad_13@scope_29': 180.0}; differs from the expected answer: True
- rationale: Fund Boston text ad_12 with $55 (its in-force limit): $9 per order and 4% uninstall. Boston video is cheaper at $6 but 12% uninstall fails the 10% limit. Seattle's cap is $0, so the pending text result (settles 06-08) can't change booking. $125 stays unallocated.
- case USD: 0.0948

