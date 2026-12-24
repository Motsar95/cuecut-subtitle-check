"""Offline caption speed and phrase checks for SRT and WebVTT. Python 3.9+."""
import argparse
import html
import json
from pathlib import Path
import re

STAMP = r"((?:\d+:)?\d{2}:\d{2}[.,]\d{3})"
RANGE = re.compile(STAMP + r"\s+-->\s+" + STAMP + r"(?:\s+.*)?")
def millis(s):
    h, m, sec, ms = ([0] + list(map(int, re.split(r"[:,.]", s))))[-4:]
    if m >= 60 or sec >= 60:
        raise ValueError("Invalid timestamp: " + s)
    return ((h * 60 + m) * 60 + sec) * 1000 + ms

def check(source, phrase="", limit=18):
    rows, tokens = [], []
    source = source.lstrip("\ufeff").replace("\r\n", "\n")
    for block in re.split(r"\n[ \t]*\n+", source.strip()):
        lines = block.strip().splitlines()
        if not lines or lines[0].split()[0] in ("WEBVTT", "NOTE", "STYLE", "REGION"):
            continue
        i = 0 if "-->" in lines[0] else 1
        match = RANGE.fullmatch(lines[i].strip()) if len(lines) > i else None
        if not match:
            raise ValueError("Invalid cue near " + lines[0][:40])
        start, end = map(millis, match.groups())
        if end <= start:
            raise ValueError("Non-positive cue duration")
        text = html.unescape(re.sub(r"<[^>]*>", "", " ".join(lines[i+1:])))
        text = " ".join(text.split())
        if not text:
            raise ValueError("Empty cue")
        speed = 1000 * len(text) / (end - start)
        tokens.extend((w, len(rows)) for w in re.findall(r"\w+", text.casefold()))
        rows.append(dict(start_ms=start, end_ms=end, text=text,
                         cps=round(speed, 2), fast=speed > limit))
    if not rows:
        raise ValueError("No captions found")
    words = re.findall(r"\w+", phrase.casefold())
    hits = []
    if words:
        for i in range(len(tokens) - len(words) + 1):
            if all(tokens[i+j][0] == w for j, w in enumerate(words)):
                a, b = tokens[i][1], tokens[i+len(words)-1][1]
                hits.append(dict(first=a+1, last=b+1, start_ms=rows[a]["start_ms"],
                                 end_ms=rows[b]["end_ms"]))
    return dict(cues=len(rows), fast=[i+1 for i,r in enumerate(rows) if r["fast"]],
                hits=hits, captions=rows)

if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("file", type=Path)
    p.add_argument("--find", default="")
    p.add_argument("--cps", type=float, default=18)
    args = p.parse_args()
    if not 0 < args.cps < float("inf"):
        p.error("Use a positive, finite speed")
    try:
        print(json.dumps(check(args.file.read_text(encoding="utf-8-sig"),
                               args.find, args.cps), indent=2))
    except (OSError, ValueError) as exc:
        p.error(str(exc))
