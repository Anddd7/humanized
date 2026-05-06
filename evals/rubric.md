# Humanized Skill Evaluation Rubric

Purpose: provide a shared scoring language for evaluating the humanized skill outputs and the case library itself.

## Score Scale

- `-1` 典型坏味道，需要立即修改
- `0` partial，可能有坏味道，需要人工判断后再改
- `1` 可以接受，但有上升空间
- `2` pass，表达自然且符合该组目标

## Automatic Dimensions (L1-L2)

These are suitable for fast checks with `evals/checker.py`.

- L1.1 Forbidden words and patterns
- L1.2 Forbidden punctuation patterns
- L1.3 Structural template patterns (`首先...其次...最后`, `接下来让我们`)
- L1.4 Empty-tool-name / generic-tool mentions (`一个AI工具`, `某个模型`)
- L2.1 Opening specificity (is the opening concrete rather than macro/teachy?)
- L2.2 Sentence-length variety
- L2.3 Presence of oral transitions when the text needs a spoken cadence
- L2.4 Excessive bullet/list usage
- L2.5 Edge-case flags (too short, chat-style prompt, mixed language)

## Manual Dimensions (L3-L4)

These still require human judgment.

- L3.1 Evidence for claims
- L3.2 Author position and boundaries
- L3.3 Empathy and non-preachy posture
- L4.1 Human-feel final judgment

## Automated Score Guidance

- `-1`: any hard blocker in L1, or obvious template/bad-smell content that should be rewritten immediately
- `0`: no hard blocker, but the text is weak, ambiguous, or is an edge case that needs human review before deciding
- `1`: generally acceptable; the text is readable and specific enough, but one or two improvements are still obvious
- `2`: clean and strong; concrete, natural, and aligned with the expected style for that group

## Case Library Expectations

- Negative or mixed cases use `original_text`, `original_text_1`, `original_text_2`, etc.
- Positive cases use `positive_text_1`, `positive_text_2`, etc.
- Each subcase can declare an expected score:
  - negative/mixed cases: `expected_score_1`, `expected_score_2`, ...
  - positive cases: `expected_score_positive_1`, `expected_score_positive_2`, ...

Suggested interpretation:

- Negative cases should usually target `-1` or `0`
- Positive cases should usually target `1` or `2`

## Evaluation Procedure

1. Run the automated checker against each case text.
2. Record the checker output and the overall automatic score (`auto_score`).
3. Compare `auto_score` with the case's expected score when present.
4. For medium/strong modes, run guided human review for L3-L4.
