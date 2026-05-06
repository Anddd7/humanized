#!/usr/bin/env python3
"""
Fast static checker for Humanized SKILL texts.

Usage: python3 evals/checker.py <path-to-text-file>

Outputs JSON with rule hits, obvious bad-smell summaries, and a lightweight
`auto_score` in the -1..2 range.
"""
import sys
import re
import json

FORBIDDEN_WORDS = [
    r"说白了",
    r"这意味着",
    r"意味着什么",
    r"本质上",
    r"换句话说",
    r"不可否认",
    r"综上所述",
    r"值得注意的是",
    r"随着技术的不断进步",
    r"本文将讨论",
    r"很多人也说",
    r"敬请斟酌",
    r"专家表示",
    r"很多研究支持这一点",
    r"符合预期",
    r"性能指标见表",
    r"首先\W*其次\W*最后",
]

FORBIDDEN_PATTERNS = [
    r"[\u4e00-\u9fff]:[“\"]",  # ASCII colon inside Chinese sentence
    r"。\s*——",  # mixed sentence stop plus em dash continuation
]

STRUCTURE_PATTERNS = [
    r"接下来让我们",
    r"让我们来看看",
    r"在当今.*时代",
    r"第一步[，,:：]",
    r"第二步[，,:：]",
    r"第三步[，,:：]",
    r"方法一[：:]",
    r"方法二[：:]",
    r"我们总结来看",
]

GENERIC_TOOL_PATTERNS = [
    r"一个AI工具",
    r"某个模型",
    r"某种工具",
]

ABSOLUTE_CLAIM_PATTERNS = [
    r"毫无疑问",
    r"最优解",
    r"所有问题",
    r"所有团队都能",
    r"两周内见效",
    r"绝对改变人生",
    r"行业第一",
]

GENERIC_EVIDENCE_PATTERNS = [
    r"很多研究",
    r"很多人也说",
    r"专家表示",
]

PROMO_PERSONA_PATTERNS = [
    r"点赞",
    r"在看",
    r"转发三连",
    r"星标",
    r"愚钝如我",
]

TONE_RISK_PATTERNS = [
    r"尼玛",
    r"卧槽",
    r"牛逼",
    r"你应该立刻停止",
]

REVIEW_NEEDED_PATTERNS = [
    r"有潜力",
    r"表现一般",
    r"结果非常好",
]

ORAL_TRANSITIONS = [
    "说实话",
    "坦率地讲",
    "回到",
    "顺着",
]

def load_text(path):
    with open(path, 'r', encoding='utf-8') as f:
        return f.read()

def count_matches(text, patterns):
    results = {}
    for p in patterns:
        c = len(re.findall(p, text))
        results[p] = c
    return results

def nonzero_hits(results):
    return {pattern: count for pattern, count in results.items() if count}

def sentence_length_variation(text):
    # approximate: split by punctuation into sentences and measure lengths
    sents = re.split(r'[。！？\n]', text)
    lens = [len(s.strip()) for s in sents if s.strip()]
    if not lens:
        return {"mean":0, "stdev":0, "count":0}
    import statistics
    return {"mean": statistics.mean(lens), "stdev": statistics.pstdev(lens), "count": len(lens)}

def list_usage(text):
    marker_count = len(re.findall(r'^\s*(?:[-*]|\d+\.)\s+', text, flags=re.M))
    return {
        'marker_count': marker_count,
        'excessive_list_usage': marker_count >= 3,
    }

def edge_flags(text):
    stripped = text.strip()
    return {
        'too_short': len(stripped) < 30,
        'chatty_question': bool(stripped) and stripped.endswith(('?', '？')) and len(stripped) <= 40,
        'mixed_language': bool(re.search(r'[A-Za-z]', text)) and bool(re.search(r'[\u4e00-\u9fff]', text)),
    }

def auto_score(res, text):
    hard_blocker_count = (
        sum(res['forbidden_words'].values())
        + sum(res['forbidden_patterns'].values())
        + sum(res['structure_patterns'].values())
        + sum(res['generic_tool_mentions'].values())
        + sum(res['absolute_claim_patterns'].values())
        + sum(res['generic_evidence_patterns'].values())
        + sum(res['promo_persona_patterns'].values())
        + sum(res['tone_risk_patterns'].values())
    )
    review_needed_count = sum(res['review_needed_patterns'].values())
    edge_needs_review = any(res['edge_flags'].values())
    opening_concrete = res['l2_checks']['opening_concrete']
    sentence_variety = res['l2_checks']['sentence_variety_stdev']
    oral_transitions_present = res['l2_checks']['oral_transitions_present']
    excessive_list_usage = res['list_usage']['excessive_list_usage']

    if hard_blocker_count > 0:
        return -1, 'hard blocker detected'
    if edge_needs_review:
        return 0, 'edge case requires human review'
    if review_needed_count > 0:
        return 0, 'weak or generic wording needs review'
    if opening_concrete and oral_transitions_present and sentence_variety and not excessive_list_usage:
        return 2, 'clean with strong positive signals'
    if opening_concrete or oral_transitions_present or sentence_variety:
        return 1, 'acceptable but still improvable'
    return 0, 'clean but weak or overly generic'

def run_checks(text):
    res = {}
    res['forbidden_words'] = count_matches(text, FORBIDDEN_WORDS)
    res['forbidden_patterns'] = count_matches(text, FORBIDDEN_PATTERNS)
    res['structure_patterns'] = count_matches(text, STRUCTURE_PATTERNS)
    res['generic_tool_mentions'] = count_matches(text, GENERIC_TOOL_PATTERNS)
    res['absolute_claim_patterns'] = count_matches(text, ABSOLUTE_CLAIM_PATTERNS)
    res['generic_evidence_patterns'] = count_matches(text, GENERIC_EVIDENCE_PATTERNS)
    res['promo_persona_patterns'] = count_matches(text, PROMO_PERSONA_PATTERNS)
    res['tone_risk_patterns'] = count_matches(text, TONE_RISK_PATTERNS)
    res['review_needed_patterns'] = count_matches(text, REVIEW_NEEDED_PATTERNS)
    res['oral_transitions'] = {k: text.count(k) for k in ORAL_TRANSITIONS}
    res['sentence_length'] = sentence_length_variation(text)
    res['list_usage'] = list_usage(text)
    res['edge_flags'] = edge_flags(text)
    res['obvious_bad_smells'] = {
        'forbidden_words': nonzero_hits(res['forbidden_words']),
        'forbidden_patterns': nonzero_hits(res['forbidden_patterns']),
        'structure_patterns': nonzero_hits(res['structure_patterns']),
        'generic_tool_mentions': nonzero_hits(res['generic_tool_mentions']),
        'absolute_claim_patterns': nonzero_hits(res['absolute_claim_patterns']),
        'generic_evidence_patterns': nonzero_hits(res['generic_evidence_patterns']),
        'promo_persona_patterns': nonzero_hits(res['promo_persona_patterns']),
        'tone_risk_patterns': nonzero_hits(res['tone_risk_patterns']),
    }
    # simple L1 pass
    l1_pass = all(v==0 for v in res['forbidden_words'].values()) and all(v==0 for v in res['forbidden_patterns'].values()) and all(v==0 for v in res['structure_patterns'].values()) and all(v==0 for v in res['generic_tool_mentions'].values()) and all(v==0 for v in res['absolute_claim_patterns'].values()) and all(v==0 for v in res['generic_evidence_patterns'].values()) and all(v==0 for v in res['promo_persona_patterns'].values()) and all(v==0 for v in res['tone_risk_patterns'].values())
    # L2 lightweight: opening concrete -> check first sentence length and presence of '当今' etc
    first_line = text.strip().splitlines()[0] if text.strip() else ''
    opening_concrete = not bool(re.search(r"在当今|随着.*发展|首先|本文将|以下", first_line)) and len(first_line) > 10
    l2_checks = {
        'opening_concrete': opening_concrete,
        'sentence_variety_stdev': res['sentence_length']['stdev'] > 5,
        'oral_transitions_present': sum(res['oral_transitions'].values()) >= 1,
        'excessive_list_usage': not res['list_usage']['excessive_list_usage'],
    }
    res['l1_pass'] = l1_pass
    res['l2_checks'] = l2_checks
    res['l2_pass'] = l2_checks['opening_concrete'] and l2_checks['oral_transitions_present']
    score, reason = auto_score(res, text)
    res['auto_score'] = score
    res['auto_score_reason'] = reason
    return res

def main():
    if len(sys.argv) < 2:
        print('Usage: checker.py <file>')
        sys.exit(2)
    path = sys.argv[1]
    text = load_text(path)
    res = run_checks(text)
    print(json.dumps(res, ensure_ascii=False, indent=2))

if __name__ == '__main__':
    main()
