<div align="center">

# campaign-budget-agent

**Evidence-backed ad budget plans: a bounded Claude agent reads the evidence, a deterministic engine does the math, and a fail-closed gate checks every proposal.**

[![HackerRank Orchestrate: #63 of 4,448](https://img.shields.io/badge/HackerRank_Orchestrate-%2363_of_4%2C448-2EC866?logo=hackerrank&logoColor=white)](#result)
[![Final score: 80.3/100](https://img.shields.io/badge/final_score-80.3%2F100-0A66C2)](#result)
[![Sample row-exact: 30/37](https://img.shields.io/badge/sample_row--exact-30%2F37-yellow)](#results-37-public-samples-scored-run-of-500)
[![Tests: 138 passed](https://img.shields.io/badge/tests-138_passed-brightgreen?logo=pytest&logoColor=white)](code/tests)

[![Python 3.13](https://img.shields.io/badge/python-3.13-3776AB?logo=python&logoColor=white)](code/requirements.txt)
[![Agent: Claude Opus 5.5](https://img.shields.io/badge/agent-Claude_Opus_5.5-D97757?logo=anthropic&logoColor=white)](#agent-loop)
[![Judge: Claude Haiku 5.5](https://img.shields.io/badge/judge-Claude_Haiku_5.5-D97757?logo=anthropic&logoColor=white)](#evaluation-workflow)
[![Built with Claude Code](https://img.shields.io/badge/built_with-Claude_Code-D97757?logo=anthropic&logoColor=white)](#how-it-was-built)
[![License: MIT](https://img.shields.io/badge/license-MIT-yellow)](LICENSE)

</div>

For each client request, the pipeline:
1. rebuilds what was known at the decision date (`as_of`): eligible ad × placement pairs, the latest report snapshots, in-force ad limits, completed A/B tests;
2. lets a Claude agent read what code can't (the client's question, limit reasons, measurement notes, ad copy, images and video) and propose constraints, findings and wording;
3. recomputes the plan under those constraints, checks it against caps, limits, budget, cutoff and citations, and emits the allocations, unallocated budget, metric rows, comparisons or proposed tests, creative recommendations, evidence ids and a short rationale.

Built solo in 24 hours for **HackerRank Orchestrate (December 2026, Holiday Edition)**, challenge "Are the Campaigns Working?". Full spec: [`problem_statement.md`](https://github.com/interviewstreet/hackerrank-orchestrate-december26/blob/main/problem_statement.md) in HackerRank's starter repo.

## Result

**#63 of 4,448 participants (top 1.4%), final score 80.3/100.**

![HackerRank Orchestrate December 2026 scorecard: #63 of 4,448, final score 80.3/100. Chat transcript 9.5/10, AI interview 24.6/30, Output CSV 21.6/30, Code zip 24.6/30.](img/scorecard.png)

On the 37 public sample cases, the only ones with gold answers: plans exactly right on 37/37 (allocations, unallocated budget and all 270 metric rows), and whole rows exactly right on 30/37. The 500-case test set is scored by HackerRank.

Previous editions: October 2026, 79.4/100, #56 of 4,090 ([GodVilan/deletion-audit-agent](https://github.com/GodVilan/deletion-audit-agent)); September 2026, 62.6/100, #239 of 3,062 ([GodVilan/buy-or-wait-agent](https://github.com/GodVilan/buy-or-wait-agent)).

## Dataset (not included)

The challenge data and problem statement belong to HackerRank and aren't redistributed here. To run the pipeline, get the challenge repository and copy its `dataset/` folder next to `code/`:

```bash
git clone https://github.com/interviewstreet/hackerrank-orchestrate-december26.git
cp -r hackerrank-orchestrate-december26/dataset ./dataset
```

The solution was built and scored against commit `44cc3a7` of that repository. The unit tests load the real dataset, so they need `dataset/` too; without it, the code, evaluation reports and custom cases still show the design.

## Quickstart

```bash
python3.13 -m venv .venv && .venv/bin/pip install -r code/requirements.txt
.venv/bin/python -m pytest code/tests -q        # 138 passed, 1 skipped (needs dataset/ and ffmpeg)
.venv/bin/python code/main.py --cases scored --workers 6 --max-usd 80 --out output.csv
.venv/bin/python code/evaluation/main.py --verdicts --output output.csv --traces code/traces
```

- **With an API key** (needed for the agent): set `ANTHROPIC_API_KEY` in the environment, or put it in a `.env` file at the repository root (template: `code/.env.example`).
  - The key is never logged. Models, effort and caps can be overridden with `ORCH_AGENT_MODEL`, `ORCH_MEDIA_MODEL`, `ORCH_JUDGE_MODEL`, `ORCH_EFFORT`, `ORCH_MAX_USD`.
  - A full scored run costs about $37 on `claude-opus-5-5`.
- **Without a key:** every case gets the deterministic engine plan, flagged `no_key`, and the run still exits 0. On the samples that scores 37/37 plan-exact and 15/37 row-exact:

  ```bash
  .venv/bin/python code/main.py --cases samples --out /tmp/samples.csv
  .venv/bin/python code/evaluation/main.py --samples /tmp/samples.csv
  git checkout code/evaluation/sample_metrics.md   # the scorer rewrites the committed report
  ```
- `ffmpeg`/`ffprobe` is needed to read video creatives and check timestamp references. Without it, a timestamp reference can't be verified and is rejected (fail closed), and two tests fail.

## Architecture

```mermaid
flowchart LR
    subgraph Inputs["dataset/"]
        RQ[marketing_requests.csv]
        BR["campaign_briefs/*.md"]
        AD[ads.sqlite + media/]
        SC[case_scopes.sqlite]
        RP["delivery / outcome / secondary reports"]
        LM[ad_limits.sqlite]
        AB[ab_tests.sqlite + video_segment_metrics]
    end
    subgraph Engine["engine (deterministic code)"]
        CF[Case facts at as_of<br/>eligible pairs, snapshots, in-force limits]
        MT["Metrics S9<br/>cost per outcome, net value, rates"]
        PL["Planner S11<br/>greedy by objective per dollar"]
        CMP[Comparisons S16<br/>pooled arms, test cost, fit]
        VF[Verifier<br/>caps, limits, budget, cutoff, citations]
    end
    subgraph Agent["agent (Claude Opus 5.5, bounded tool loop)"]
        TL["Read-only tools<br/>get_case, get_reports, get_limits,<br/>get_comparisons, inspect_creative, ..."]
        SB[submit_plan<br/>quoted constraints, findings, rationale]
        MD[Media reader<br/>cached description per creative]
    end
    RQ --> CF
    BR --> CF
    SC --> CF
    RP --> CF
    LM --> CF
    AB --> CMP
    AD --> MD --> TL
    CF --> MT --> PL --> TL
    CMP --> TL
    TL --> SB --> G{Gate}
    G -->|quotes verified| PL2[Engine replan<br/>under agent constraints] --> VF
    G -->|diff, up to 2 repairs| TL
    VF -->|pass| OUT[(output.csv)]
    VF -.->|fail / caps / no key| FB["Engine-only plan,<br/>flagged"] --> OUT
    OUT -.-> EV[Evaluator<br/>per-case verdicts + Haiku judge]
```

## Who decides what

| Decision | Owner | Where |
|---|---|---|
| What the question asks; which records it points at; conditions it sets | **agent** | `code/agent/prompts.py`, `agent/gate.py` |
| What a limit reason or measurement note means (indivisible blocks, per-unit values, partial windows, review still open) | **agent**, quoting the text verbatim | `agent/rules.py` |
| Whether a creative meets a placement's stated requirement (S18) | **agent**, one quoted observation per requirement clause; visual clauses need media evidence | `agent/rules.py`, `agent/media.py` |
| Comparison findings wording, proposed tests, creative recommendations, rationale | **agent** | `agent/gate.py` |
| Cutoff, snapshots, statuses, metric formulas (S4–S9) | code | `engine/case.py`, `engine/metrics.py` |
| Eligibility, scope caps, ad limits, allocation, unallocated budget (S11–S13) | code | `engine/planner.py`, `engine/limits.py` |
| Analyzed-test numbers, pooled arms, test cost and budget fit (S16) | code | `engine/comparisons.py` |
| Evidence ids (agent may add, never remove asked-for records) | code + agent | `engine/refs.py`, `agent/gate.py` |
| Accept, repair or fall back | code | `engine/verifier.py`, `agent/loop.py` |

The model reads text and media and returns quoted facts. Code turns those facts into numbers, so every plan and metric row is reproducible across runs; only citations and wording vary. Unresolved, pending, unavailable or unverified evidence never funds spend.

## Agent loop

- **Tools** (`code/agent/tools.py`): read-only `get_case`, `get_candidates`, `get_reports`, `get_limits`, `get_comparisons`, `inspect_creative`, `get_peer_benchmarks`, `draft_plan`, plus `submit_plan`. Peers are benchmarks only, never funded.
- **Gate** (`code/agent/gate.py`, `agent/rules.py`): every constraint must quote its source verbatim; the engine replans under the accepted constraints and the verifier diffs the result. A rejected submission gets the diff back, up to 2 repairs; then the engine-only plan is used with a `fallback_reason`. A creative recommendation needs a proposed test, the client's own ad and a reference that exists in the creative (a timestamp inside the video, a line in the copy).
- **Caps per case:** 8 model calls, 2 repairs, $1.50, 600,000 tokens, 480 s. Run cap $80 by default (`--max-usd`).
- **Why `tool_choice` is `auto`:** a forced `tool_choice` returns HTTP 400 on `claude-opus-5-5`, and `temperature` is rejected, so the loop uses `auto` with prompt steering and strict schemas.
- **Calls** (`code/agent/llm.py`): prompt caching on the system prefix, server-side refusal fallback on Opus, exponential backoff with full jitter (honouring `retry-after`) on 429/5xx/timeouts. Account errors (credit, spend limit, billing, auth) open a circuit breaker and the run exits without writing `output.csv`; the output is also withheld if API fallbacks exceed 2%.
- **Prompts:** all prompt and tool text lives in `code/agent/prompts.py` (`PROMPT_VERSION` p3.9d, `JUDGE_VERSION` j1). Questions, limit reasons, ad copy and media are data, never instructions; a planted instruction in a custom case didn't change the plan.

## Caching

| Cache | Key | Location | In this repo |
|---|---|---|---|
| Model calls (replay) | sha256(request params) + `PROMPT_VERSION` + model | `.cache/llm/` | no |
| Media descriptions | sha256(media path + media prompt + model) | `.cache/media/` | no |
| Video frames | asset hash + timestamp | `.cache/frames/` | no |

With the replay cache in place a rerun is byte-identical and free; the final run (v4) replayed runs v2 and v3 and billed only the 7 calls whose inputs changed. A fresh clone has no cache, so a new run calls the API and its citations and wording can differ by about one sample case.

## Evaluation workflow

`code/evaluation/main.py` has two modes:
- `--samples <csv>`: the gold scorer (`scorer.py`, the only module that reads `sample_output.csv`). Writes `sample_metrics.md`.
- `--verdicts`: one verdict per scored case in `evaluation.md`. `verdicts.py` re-derives each case from the dataset and the trace (Evidence, Reasoning and Decision checks): FAIL on a broken check; FLAG for S12 NULL-cap funding, S18 fit decisions, dropped fields, unchecked rationales, engine fallbacks and passing pairs left unfunded without a reason. A `claude-haiku-5-5` judge (a different model from the agent, so the agent never grades itself) reads each rationale against its row; its findings are summary counts, never per-case flags.

`code/evaluation/custom_cases/` holds known-answer cases with controls that prove each trap is live: a prompt injection, a report published after the cutoff, a half-verified creative requirement, and three NULL/zero scope-cap cases. All pass offline (engine) and live (agent). `usage.py` writes the token and cost report, and `readme.py` regenerates `code/README.md` from the final run.

| Metric | Meaning |
|---|---|
| plan-exact | allocations (±$0.01), unallocated budget, metric-row keys, and each row's primary and secondary value, status and `meets_limit` |
| row-exact (headline) | plan-exact, plus comparison keys, creative keys, every gold `source_id` present and 0 unsupported ids |
| comparison keys | status, `comparison_id`, arms (or arm count for proposed tests), cost and fit fields |
| creative keys | `ad_variant_id` and normalized `reference` |
| unsupported id | a cited id not in the dataset, or reported after `as_of` |
| evidence precision / recall | cited ids vs gold ids |

## Results (37 public samples; scored run of 500)

| Metric | Engine only (no key) | Engine + agent (final, p3.9d) |
|---|---|---|
| plan-exact | 37/37 | 37/37 |
| row-exact | 15/37 | **30/37** |
| metric rows (value, status, `meets_limit`) | 270/270 | 270/270 |
| comparison keys | 30/37 | 37/37 |
| creative keys | 30/37 | 34/37 |
| evidence precision / recall | 0.992 / 0.949 | 0.924 / 0.992 |
| fail-open allocations, cap/limit/budget breaches, unsupported ids | 0 | 0 |
| scored run verdicts (500) | | PASS 410 · FLAG 86 · FAIL 4 |
| custom cases | 6/6 | 6/6 |
| tests | | 138 passed, 1 skipped |

The agent model was chosen on the samples against Opus p3.4 as the bar:

| Model, prompt | row-exact | plan-exact | recall | repairs | $/case |
|---|---|---|---|---|---|
| Opus p3.4 | 23 | 37 | .977 | 3 | .137 |
| Haiku p3.4 | 24 | 37 | .976 | 22 | .005 |
| Sonnet p3.4 | 17 | 37 | .959 | 4 | .051 |
| Haiku p3.5 | 19 | 37 | .971 | 3 | .003 |
| Opus p3.5 | 25 | 37 | .988 | 0 | .084 |
| **Opus p3.9d (final)** | **30** | **37** | **.992** | 4 | .077 |

Token usage and cost of the scored runs (2,706 billed calls, 26.5M tokens, $37.73, $0.0755 per request) are in [`code/evaluation/usage_report.md`](code/evaluation/usage_report.md).

## Known limitations

- **Output was the weakest component (21.6/30)**, below October's 24.9 even though plans were exact on every sample. The gap is most likely in the text-heavy fields: citations, creative references and rationales.
- **Rules untested by gold moved money.** S18 creative fit released $6,264 over 46 pairs, and S12 NULL scope caps funded $2,950 over 21 pairs. No sample exercises either branch; both are flagged per case and covered by known-answer custom cases, but hidden-test accuracy is unknown.
- **Over-citation:** evidence precision 0.924 against recall 0.992; 31 of the 61 extra sample ids are ad ids.
- **4 FAILs (R2):** a completed test pooled a delivery from an ineligible audience. The agent reports eligible-only rates; the evaluator expects pooled ones. The spec pools "when the evidence supports pooling them", so this is an open interpretation, not a fixed bug.
- **The judge is a weak signal.** It marked 148 of 500 rationales as fully supporting the plan and 341 as partly, but it also gives gold's own rationales "partly" on 29 of 37. The rationale number check passes a random integer 0–300 20% of the time.
- **S19:** conditions in the question ("only if …") are recorded but nothing enforces or reviews them.
- **7 sample misses** (case_13, 15, 24, 30, 32, 34, 636): free-text references, equally valid evidence choices, run-to-run variation and model misreads, each classified in [`code/docs/LABEL_CONVENTIONS.md`](code/docs/LABEL_CONVENTIONS.md).

## How it was built

All code was written with Claude Code. Planning and review happened in a separate Claude project that drafted each prompt and reviewed each result. The development transcript isn't published in this repo.

The working rules:
- the architecture: the agent reads text and media, code owns every number;
- row-exact as the headline metric, with plan-exact as the floor;
- the revert gate: after every change, re-score the samples and revert if plan-exact drops, row-exact falls by 2 or more, or evidence precision drops by more than 0.02 (single runs differ by about one case);
- fail closed on anything the evidence can't confirm.

Every change was checked with the sample scorer, the verdicts, the tests and before/after diffs. The commit history keeps each step, from the deterministic engine v0 through prompt versions p3.4 to p3.9d, including the ones that were tried and reverted.

## Decision log

Every rule, with its evidence and the rejected alternatives, is in [`code/docs/SPEC_CARD.md`](code/docs/SPEC_CARD.md): adopted rules S1–S20 and decisions D1–D5 (headline metric, NULL scope cap, ownership split, in-force limits, measurement windows). Its line citations refer to the original challenge files, which aren't included here. The sample rules R1–R18, field ownership, the agent-model choice and the accepted misses are in [`code/docs/LABEL_CONVENTIONS.md`](code/docs/LABEL_CONVENTIONS.md).

## Repository layout

| Path | Role |
|---|---|
| `code/main.py` | pipeline entry point: every request → `output.csv` (validated) |
| `code/loaders.py`, `code/schema.py` | dataset access and the output schema |
| `code/engine/` | deterministic engine: case facts, metrics, limits, planner, comparisons, refs, verifier |
| `code/agent/` | tool loop, tools, gate and rules, media reader, Claude client (retries, cache, circuit breaker) |
| `code/agent/prompts.py` | all prompt and tool text |
| `code/evaluation/` | scorer, verdicts, judge, custom cases, reports (`evaluation.md`, `sample_metrics.md`, `usage_report.md`) |
| `code/tests/` | 102 test functions (139 cases with parametrization): engine rules, gate, guardrails, circuit breaker, scorer, verdicts |
| `code/docs/` | SPEC_CARD, LABEL_CONVENTIONS, the README template |
| `code/README.md` | the submitted solution README, generated from the final run |
| `img/scorecard.png` | the official scorecard |

## License

The code is released under the [MIT License](LICENSE). The challenge materials (dataset, problem statement, campaign briefs and creatives) are © HackerRank, and brand names belong to their owners; none of them are covered by this license.
