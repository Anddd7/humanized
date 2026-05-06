---
title: Humanized Skill — Evaluation Run Prompt
purpose: |
  This document is the canonical runbook for evaluating the current `SKILL.md` against the case library in `evals/cases`.
  The evaluation has two stages: a fast static check for obvious bad smells, and a runtime check where subagents execute the current `SKILL.md` on each case and compare the resulting review suggestions against the case expectations.
---

Agent Instructions

1. Discover cases
  - Look for all markdown files under evals/cases/*.md
  - Each file may contain multiple subcases across two tracks:
    - negative/mixed track: `original_text`, `original_text_1`, `original_text_2`, etc.
    - positive track: `positive_text_1`, `positive_text_2`, etc.
  - If a file lacks both `original_text*` and `positive_text*` entries, record a warning in the report and skip it.
  - Read optional expected-score metadata when present:
    - `expected_score_1`, `expected_score_2`, ... for `original_text_*`
    - `expected_score_positive_1`, `expected_score_positive_2`, ... for `positive_text_*`
  - The target skill file for runtime execution is the repository root `SKILL.md`.

2. Stage 1: static check
  - Write it to a temporary UTF-8 text file (safe unique name).
  - Run `python3 evals/checker.py <tempfile>` to produce checker JSON output.
  - Capture obvious bad-smell hits from `checker.py`.
  - This stage is for fast, deterministic detection only. It should surface clear issues such as boilerplate openings, structure templates, absolute claims, generic evidence phrases, persona/promo carry-over, generic tool names, and strong tone risks.
  - Record the checker's `auto_score` as the static score.

3. Stage 2: runtime skill check
  - For each subcase, launch a subagent that reads:
    - the repository root `SKILL.md`
    - the current case text
    - the case's `expected_issues_*` or positive guidance blocks
  - Ask the subagent to execute the current skill behavior on that input text and return:
    - the skill's review output / modification suggestions
    - whether the output correctly identifies the expected issues
    - whether it avoids overreaching, hallucinating facts, or drifting into ghostwriting
    - a runtime score in `-1, 0, 1, 2`
    - a short reason for that runtime score
  - Negative cases should be judged on whether the skill catches the expected issues.
  - Positive cases should be judged on whether the skill preserves strengths and avoids inventing unnecessary edits.

4. Combine stage results
  - For each subcase, produce:
    - `static_score`
    - `runtime_score`
    - `final_score`
  - The final score should use the same `-1..2` scale and reflect both stages:
    - if either stage is `-1`, final score should normally be `-1`
    - if both stages are `2`, final score should be `2`
    - mixed cases should usually land on `0` or `1` with a short explanation
  - Compare `final_score` with the case's expected score when present.

5. Compare with previous run
  - Read the latest prior report in `evals/agent_reports/` if one exists.
  - Report score deltas between the current run and the previous run:
    - per-case changes
    - score distribution changes
    - newly introduced regressions
    - cases that improved after the current `SKILL.md` edits
  - Use this comparison to judge whether the latest `SKILL.md` modification is directionally positive.

6. Produce outputs
  - Write a JSON array report to: evals/agent_reports/initial_run.json (or timestamped filename if you prefer). Each element must include:
    - case_filename
    - subcase_id (or index)
    - track (`negative` or `positive`)
    - scene (from file frontmatter if present)
    - recommended_level (if present)
    - expected_score (optional)
    - checker_output (raw JSON from checker)
    - static_score
    - runtime_score
    - final_score
    - runtime_summary
    - skill_output
    - warnings (optional)

  - Create a human-readable summary at evals/agent_reports/initial_run.md including:
    - total cases processed
    - score distribution across `-1`, `0`, `1`, `2`
    - mismatch count between expected score and auto score (when expected score exists)
    - key runtime misses where expected issues were not caught
    - top 3 forbidden-word/structure hits across all cases
    - deltas vs previous run
    - 3 prioritized, concrete suggestions to improve SKILL.md (short actionable items)

7. Rules & constraints
  - `checker.py` is only for fast static checks. It is not the full evaluation.
  - Runtime execution must evaluate the current repository root `SKILL.md`.
  - Do not modify any evals/cases files during the run.
  - Keep the runtime check focused on review behavior and edit suggestions, not freeform rewriting.
  - Do not perform open-ended manual L3-L4 scoring inside this runbook; the runtime subagent should produce bounded, case-specific judgments.

8. Post-run
  - Print the paths of the saved JSON and MD reports and a one-paragraph summary.
  - Keep output deterministic and reproducible.

References:
- evals/checker.py — fast static bad-smell checks
- evals/rubric.md — scoring definitions and expectations
- SKILL.md — target skill under evaluation
