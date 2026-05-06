---
title: Humanized Skill — Evaluation Run Prompt
purpose: |
  This document is the canonical prompt / runbook an agent should use to start an automated evaluation run (L1-L2) over the case library in evals/cases.
  Use evals/checker.py and follow the rubric in evals/rubric.md. Save machine report to evals/agent_reports/ and human summary there as well.
---

Agent Instructions (automated L1-L2 run)

1. Discover cases
  - Look for all markdown files under evals/cases/*.md
  - Each file may contain multiple subcases. Extract each subcase's original_text block. The common keys used in this repo are `original_text`, `original_text_1`, `original_text_2`, etc.
  - If a file lacks any original_text entry, record a warning in the report and skip it.

2. For each extracted original_text value
  - Write it to a temporary UTF-8 text file (safe unique name).
  - Run: `python3 evals/checker.py <tempfile>` to produce checker JSON output.
  - Capture the JSON output and associate it with the case (filename + subcase id), and record l1_pass and l2_pass flags from the JSON.

3. Produce outputs
  - Write a JSON array report to: evals/agent_reports/initial_run.json (or timestamped filename if you prefer). Each element must include:
    - case_filename
    - subcase_id (or index)
    - scene (from file frontmatter if present)
    - recommended_level (if present)
    - checker_output (raw JSON from checker)
    - l1_pass (bool)
    - l2_pass (bool)
    - warnings (optional)

  - Create a human-readable summary at evals/agent_reports/initial_run.md including:
    - total cases processed
    - count & percent passing L1
    - count & percent passing L2
    - top 3 forbidden-word/structure hits across all cases
    - 3 prioritized, concrete suggestions to improve SKILL.md (short actionable items)

4. Rules & constraints
  - Use only evals/checker.py for the automatic checks.
  - Do not modify any evals/cases files during the run.
  - Do not perform manual L3-L4 checks — only automated L1-L2 run.

5. Post-run
  - Print the paths of the saved JSON and MD reports and a one-paragraph summary.
  - Keep output deterministic and reproducible.

References:
- evals/checker.py — L1-L2 automated checks
- evals/rubric.md — scoring & pass thresholds
