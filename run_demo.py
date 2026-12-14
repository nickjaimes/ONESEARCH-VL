#!/usr/bin/env python3
"""
Demo / test harness for ONESEARCH-VL.
Asks 7 prepared research questions and checks each report:
- the expected kind of evidence is cited (image OCR / human-written image
  description / library passage),
- the expected keywords appear in the report,
- for questions the sources cannot answer, the "What could not be
  determined" section names the missing part instead of inventing an answer.

Run:  python3 run_demo.py
Save the real output:  python3 run_demo.py > docs/DEMO-RESULTS.md
Pure Python standard library. No vision-language model runs here.
"""
import sys
from research import research

CASES = [{'label': 'OCR - safe ground and distance', 'question': 'Where is the safe ground, and what is the distance from Riverside Park?', 'expect_kinds': ['image OCR'], 'expect_keywords': ['Hilltop School', '800'], 'expect_answered': True}, {'label': 'OCR - emergency number and next update', 'question': 'In an emergency, what do you call, and when is the next flood update?', 'expect_kinds': ['image OCR'], 'expect_keywords': ['119', '18:00'], 'expect_answered': True}, {'label': 'Description - arrow colour and direction', 'question': 'What colour are the arrows on the evacuation route map, and where do they point?', 'expect_kinds': ['image description (human-written)'], 'expect_keywords': ['blue'], 'expect_answered': True}, {'label': 'Library - why not cross the bridge', 'question': 'Why should you not cross the bridge during a flood?', 'expect_kinds': ['library passage'], 'expect_keywords': ['weaken'], 'expect_answered': True}, {'label': 'Mixed OCR + library - go bag water', 'question': 'How much water for each person is in the go bag checklist, and when should the water be replaced?', 'expect_kinds': ['image OCR', 'library passage'], 'expect_keywords': ['3 litres', 'six months'], 'expect_answered': True}, {'label': 'Honest unknown - mayor and tomorrow weather', 'question': 'What is the name of the mayor of Riverside Park, and what will the weather be tomorrow?', 'expect_keywords': [], 'expect_unknown': ['mayor', 'tomorrow'], 'expect_cannot_answer': True}, {'label': 'Partly known - shelter opening, person in charge unknown', 'question': 'When does Hilltop School open as a shelter, and who is in charge of the shelter?', 'expect_kinds': ['library passage'], 'expect_keywords': ['as soon as a flood warning is issued'], 'expect_unknown': ['charge'], 'expect_answered': True}]

def check(case, report, info):
    problems = []
    for kind in case.get("expect_kinds", []):
        if kind not in info["kinds"]:
            problems.append("expected evidence kind not cited: " + kind)
    low = report.lower()
    for kw in case.get("expect_keywords", []):
        if kw.lower() not in low:
            problems.append("expected keyword missing: " + kw)
    unknown_section = report.split("## What could not be determined")[-1].lower()
    for kw in case.get("expect_unknown", []):
        if kw.lower() not in unknown_section:
            problems.append("could-not-determine section does not name: " + kw)
    if case.get("expect_cannot_answer") and not info["cannot_answer"]:
        problems.append("expected an honest could-not-determine answer")
    if case.get("expect_answered") and info["cannot_answer"]:
        problems.append("expected an answered report, got could-not-determine")
    return problems

def main():
    print("# Demo results - ONESEARCH-VL")
    print()
    print("Real output of `python3 run_demo.py`, run Dec 15, 2026 in the workshop.")
    print("No vision-language model ran. Image evidence is saved RapidOCR text plus")
    print("human-written descriptions; library passages are TF-IDF word matching.")
    print()
    passed = 0
    for i, case in enumerate(CASES, 1):
        report, info = research(case["question"])
        problems = check(case, report, info)
        ok = not problems
        passed += ok
        print("=" * 72)
        print("CASE %d/%d - %s - %s" % (i, len(CASES), case["label"],
                                        "PASS" if ok else "FAIL"))
        print("=" * 72)
        print()
        print(report)
        print("Check: expected kinds %s; expected keywords %s; "
              "expected could-not-determine terms %s."
              % (case.get("expect_kinds", []), case.get("expect_keywords", []),
                 case.get("expect_unknown", [])))
        print("Cited kinds: %s" % info["kinds"])
        print("Uncovered question words: %s" % info["uncovered"])
        if problems:
            for p in problems:
                print("FAIL reason: " + p)
        print()
    print("=" * 72)
    print("RESULT: %d/%d passed" % (passed, len(CASES)))
    return 0 if passed == len(CASES) else 1

if __name__ == "__main__":
    raise SystemExit(main())
