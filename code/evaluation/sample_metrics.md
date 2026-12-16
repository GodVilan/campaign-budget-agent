# Sample metrics

- predictions: `runs/p3/samples_p39d.csv`
- gold: `dataset/sample_output.csv`
- headline row-exact: **30/37**; plan-exact (G2 floor): **37/37**

| metric                             |  pass | total |    pct |
|------------------------------------|-------|-------|--------|
| row_exact                          |    30 |    37 |  81.1% |
| row_present                        |    37 |    37 | 100.0% |
| allocations                        |    37 |    37 | 100.0% |
| unallocated                        |    37 |    37 | 100.0% |
| metric_row_set                     |    37 |    37 | 100.0% |
| metric_values                      |    37 |    37 | 100.0% |
| plan_exact                         |    37 |    37 | 100.0% |
| comparisons.presence               |    37 |    37 | 100.0% |
| comparisons.status                 |    37 |    37 | 100.0% |
| comparisons.ids                    |    37 |    37 | 100.0% |
| comparisons.arms                   |    37 |    37 | 100.0% |
| comparisons.cost_fit               |    37 |    37 | 100.0% |
| comparison_keys                    |    37 |    37 | 100.0% |
| creative.presence                  |    37 |    37 | 100.0% |
| creative.ad_variant_id             |    36 |    37 |  97.3% |
| creative.reference                 |    35 |    37 |  94.6% |
| creative_keys                      |    34 |    37 |  91.9% |
| evidence.gold_ids_present          |    31 |    37 |  83.8% |
| evidence.no_unsupported            |    37 |    37 | 100.0% |
| evidence_ok                        |    31 |    37 |  83.8% |
| no_fail_open                       |    37 |    37 | 100.0% |
| no_breaches                        |    37 |    37 | 100.0% |
| row primary.value                  |   270 |   270 | 100.0% |
| row primary.status                 |   270 |   270 | 100.0% |
| row secondary.value                |   270 |   270 | 100.0% |
| row secondary.status               |   270 |   270 | 100.0% |
| row secondary.meets_limit          |   270 |   270 | 100.0% |
| evidence precision                 |         0.924 |        |
| evidence recall                    |         0.992 |        |
| evidence F1                        |         0.957 |        |
| unsupported source_ids (count)     |             0 |        |
| fail-open allocations (count)      |             0 |        |
| cap/limit/budget breaches (count)  |             0 |        |

Cases not row-exact (7): case_13, case_15, case_24, case_30, case_32, case_34, case_636
