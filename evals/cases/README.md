Case library for Humanized skill evaluation.

Each case is a markdown file containing:
- metadata block (scene, recommended_level)
- negative or mixed subcases: `original_text`, `original_text_1`, `original_text_2`, ...
- positive subcases: `positive_text_1`, `positive_text_2`, ...
- optional expected scores: `expected_score_*`, `expected_score_positive_*`
- issue notes / guidance blocks

Use these to run automated L1-L2 checks and to guide manual L3-L4 review.
