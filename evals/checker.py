#!/usr/bin/env python3
"""
Simple automated L1-L2 checker for Humanized SKILL texts.

Usage: python3 evals/checker.py <path-to-text-file>

Outputs JSON with counts and simple pass/fail flags for L1-L2.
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
    r"首先\W*其次\W*最后",
]

FORBIDDEN_PATTERNS = [
    r"\u2014\u2014",  # em dash pair
]

STRUCTURE_PATTERNS = [
    r"接下来让我们",
    r"让我们来看看",
    r"在当今.*时代",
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

def sentence_length_variation(text):
    # approximate: split by punctuation into sentences and measure lengths
    sents = re.split(r'[。！？\n]', text)
    lens = [len(s.strip()) for s in sents if s.strip()]
    if not lens:
        return {"mean":0, "stdev":0, "count":0}
    import statistics
    return {"mean": statistics.mean(lens), "stdev": statistics.pstdev(lens), "count": len(lens)}

def run_checks(text):
    res = {}
    res['forbidden_words'] = count_matches(text, FORBIDDEN_WORDS)
    res['forbidden_patterns'] = count_matches(text, FORBIDDEN_PATTERNS)
    res['structure_patterns'] = count_matches(text, STRUCTURE_PATTERNS)
    res['oral_transitions'] = {k: text.count(k) for k in ORAL_TRANSITIONS}
    res['sentence_length'] = sentence_length_variation(text)
    # simple L1 pass
    l1_pass = all(v==0 for v in res['forbidden_words'].values()) and all(v==0 for v in res['forbidden_patterns'].values()) and all(v==0 for v in res['structure_patterns'].values())
    # L2 lightweight: opening concrete -> check first sentence length and presence of '当今' etc
    first_line = text.strip().splitlines()[0] if text.strip() else ''
    opening_concrete = not bool(re.search(r"在当今|随着.*发展|首先", first_line)) and len(first_line) > 10
    l2_checks = {
        'opening_concrete': opening_concrete,
        'sentence_variety_stdev': res['sentence_length']['stdev'] > 5,
        'oral_transitions_present': sum(res['oral_transitions'].values()) >= 1,
    }
    res['l1_pass'] = l1_pass
    res['l2_checks'] = l2_checks
    res['l2_pass'] = l2_checks['opening_concrete'] and l2_checks['oral_transitions_present']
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
