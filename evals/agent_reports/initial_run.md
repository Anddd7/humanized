# Humanized Evaluation — Two-Stage Initial Run

- Total cases processed: 50
- Negative cases: 30
- Positive cases: 20
- Final score distribution: -1: 1, 0: 6, 1: 22, 2: 21
- Negative track distribution: -1: 1, 0: 2, 1: 6, 2: 21
- Positive track distribution: -1: 0, 0: 4, 1: 16, 2: 0
- Expected score mismatches: 17

## Stage Notes

- Stage 1 is `evals/checker.py` fast static checking for obvious bad smells in the source text.
- Stage 2 is runtime simulation of the current root `SKILL.md` against every case.
- Final score is runtime-led, with static checks used as confidence and false-positive context. Negative cases are not auto-failed just because the source text is intentionally bad.

## Top Static Hits

- `很多人也说` — 2 hits
- `专家表示` — 2 hits
- `牛逼` — 2 hits

## Key Runtime Misses

- `group_09_openclaw_and_khazix_tokens.md` / `original_text_3` — score -1; missed: 直接引用他人风格可能引发版权/风格绑定问题
- `group_09_openclaw_and_khazix_tokens.md` / `original_text_1` — score 0; missed: 过度绑定作者身份，不适用于通用审稿
- `group_10_edge_and_shortforms.md` / `original_text_3` — score 0; missed: 混合语言导致中文化规则不适用
- `group_08_style_and_tone.md` / `original_text_1` — score 1; missed: 可能冒犯读者或显得不专业
- `group_09_openclaw_and_khazix_tokens.md` / `positive_text_2` — score 1; missed: 不绑定特定作者人格或版权风险表达

## Delta Vs Previous Run

- Comparison is approximate because the previous `initial_run.json` used the old schema (`l1_pass`/`l2_pass`) and did not include runtime-stage results or positive cases.
- Cases with comparable history: 30
- Improved: 27
- Unchanged: 2
- Regressed: 1
- Notable per-case deltas:
  - `group_09_openclaw_and_khazix_tokens.md` / `original_text_3`: 0 -> -1 (-1)
  - `group_01_opening.md` / `original_text_3`: 0 -> 1 (+1)
  - `group_03_translation_and_chinese.md` / `original_text_3`: 0 -> 1 (+1)
  - `group_08_style_and_tone.md` / `original_text_1`: 0 -> 1 (+1)
  - `group_10_edge_and_shortforms.md` / `original_text_1`: 0 -> 1 (+1)
  - `group_01_opening.md` / `original_text_2`: 0 -> 2 (+2)

## Prioritized Suggestions

1. Remove or narrow style tokens in `SKILL.md` that create author/persona binding risk, especially `愚钝如我` and similar stock phrases; group_09 is the clearest runtime failure.
2. Add explicit handling for mixed-language inputs and short fragments: state review boundaries first, then ask for target language or minimal context before giving style advice.
3. Add a clearer rule for profanity and professionalism tradeoffs so rough spoken language is caught as a tone risk, not just “strong emotion”.
