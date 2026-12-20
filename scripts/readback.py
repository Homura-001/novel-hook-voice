#!/usr/bin/env python3
"""Find passages worth reading aloud in UTF-8 Chinese fiction. No scores or edits."""

import argparse
from collections import defaultdict
from pathlib import Path
import re


HEADING = re.compile(r"^(?:#|---$|\*\*\*$|第[零〇一二两三四五六七八九十百千万\d]+[章节回卷])")
PHRASES = re.compile(
    r"不由自主地|不由得|下意识地?|缓缓开口|话音刚落|与此同时|就在这时|"
    r"空气(?:仿佛|似乎)?凝固|毋庸置疑|值得一提的是|这意味着|这一刻他终于明白"
)


def findings(lines):
    previous = {}
    phrases = defaultdict(list)
    last_head = None
    streak = []
    for number, raw in enumerate(lines, 1):
        text = raw.strip()
        if not text:
            continue
        if HEADING.match(text):
            previous.clear()
            phrases.clear()
            last_head = None
            streak = []
            continue

        compact = re.sub(r"\s+", "", text)
        if len(compact) >= 12:
            if compact in previous:
                yield [previous[compact], number], "整段相同：回响、引文，还是误贴？"
            previous[compact] = number

        # Don't count rapid back-and-forth speech as a repetitive narrative beat.
        head = re.match(r"[\u3400-\u9fff]{3}", compact)
        key = head.group() if head else None
        if key and key == last_head:
            if len(streak) < 4:
                streak.append(number)
        else:
            streak = [number]
        last_head = key
        if len(streak) == 3:
            yield streak.copy(), f"连续同起句「{key}」：是递进，还是动作流水账？"

        for term in PHRASES.finditer(text):
            hits = phrases[term.group()]
            hits.append(number)
            if len(hits) >= 3 and hits[-1] - hits[-3] <= 12:
                if len(hits) == 3 or hits[-2] - hits[-4] > 12:
                    yield list(dict.fromkeys(hits[-3:])), f"「{term.group()}」集中出现，试读删去一处的版本。"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", type=Path, nargs="+")
    args = parser.parse_args()
    for path in args.files:
        try:
            lines = path.read_text(encoding="utf-8-sig").splitlines()
        except (OSError, UnicodeError) as error:
            parser.error(str(error))
        if not any(line.strip() for line in lines):
            parser.error(f"{path.name}: empty file")
        print(f"\n{path.name} | 复读线索，非 AI 检测")
        seen = False
        for numbers, prompt in findings(lines):
            seen = True
            print(prompt)
            for number in numbers:
                print(f"  L{number}: {lines[number - 1].strip()[:80]}")
        if not seen:
            print("未命中这些重复模式；仍需通读。")


if __name__ == "__main__":
    main()
