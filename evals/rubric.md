# Humanized Skill Evaluation Rubric

Purpose: provide objective rules for automated and manual evaluation of the humanized skill outputs and of the SKILL prompt itself.

Scoring: 0-2 per dimension (0 fail, 1 partial, 2 pass). Sum to get total.

Automatic (L1-L2) dimensions -- suitable for fast checks:
- L1.1 Forbidden words and patterns (zero hits expected)
- L1.2 Forbidden punctuation patterns (high-risk; counts)
- L1.3 Structural template patterns ("首先...其次...最后", "接下来让我们")
- L1.4 Empty-tool-name / generic-tool mentions ("AI 工具", "某个模型")
- L2.1 Opening specificity (is first sentence concrete?)
- L2.2 Sentence-length variety (detect long-run uniform sentences)
- L2.3 Presence of oral transition phrases (expected count range)
- L2.4 Excessive bullet/list usage (over-structuring)

Manual (L3-L4) dimensions -- require human judgment / guided rubric:
- L3.1 Evidence for claims (are core claims backed by scene/data?)
- L3.2 Author position & boundaries (is there a clear author stance?)
- L3.3 Empathy & non-teaching posture (does text avoid preachy tone?)
- L4.1 Human-feel final judgment (Does it read like a human?)

Pass thresholds (for automated L1-L2 check):
- Must score 2 on all L1.* items (zero prohibited matches) to pass L1
- L2: at least 3/4 of L2 checks must be >=1 and L2.1 must be >=1

Evaluation procedure:
1. Run automated L1-L2 checker against a piece of text or SKILL.md.
2. Produce a report with counts and normalized scores.
3. For medium/strong modes, run manual L3-L4 checks with human annotator following the prompts in evals/cases/*

Recommended next step: implement a script that runs the automated checks and produces JSON results.
