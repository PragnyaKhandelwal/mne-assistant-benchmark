"""Grade the blind sheet with a Gemini model through the Gemini API (cross-family grading).

Each question is sent as a separate request (a fresh conversation): the grader
instructions from grader_prompt.md followed by that question's section of
blind_sheet.md, exactly what a person would paste by hand. Uses only the Python
standard library and contacts only generativelanguage.googleapis.com.

    set GEMINI_API_KEY=...            (Windows; free key from aistudio.google.com)
    python grading/grade_gemini.py --list-models
    python grading/grade_gemini.py --model gemini-<name>

Replies are saved to _private/cross_family/<model>/<question>.md (gitignored, next to
the private A/B/C key) so they can be unblinded and compared before publishing.
"""

import argparse
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
API = "https://generativelanguage.googleapis.com/v1beta"


def packets():
    """Yield (question id, text to send) for each question in the blind sheet."""
    prompt = (ROOT / "grading" / "grader_prompt.md").read_text(encoding="utf-8")
    instructions = prompt.split("\n---\n", 1)[1].strip()
    lines = (ROOT / "grading" / "blind_sheet.md").read_text(encoding="utf-8").splitlines()
    starts = [i for i, line in enumerate(lines) if re.match(r"^## q\d{3}_", line)]
    for k, s in enumerate(starts):
        e = starts[k + 1] if k + 1 < len(starts) else len(lines)
        qid = lines[s][3:].split(":")[0]
        yield qid, instructions + "\n\n---\n\n" + "\n".join(lines[s:e]).strip() + "\n"


def request(url, key, body=None, timeout=600):
    req = urllib.request.Request(
        url,
        data=None if body is None else json.dumps(body).encode(),
        headers={"x-goog-api-key": key, "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode())


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--model", help="Gemini model id, e.g. from --list-models")
    ap.add_argument("--list-models", action="store_true", help="list models and exit")
    ap.add_argument("--only", nargs="*", default=[], help="question id prefixes")
    ap.add_argument("--overwrite", action="store_true")
    ap.add_argument("--packets", help="grade every .md packet in this folder instead of the blind sheet")
    ap.add_argument("--pause", type=float, default=60.0,
                    help="seconds to wait between questions, so the model is not overloaded")
    ap.add_argument("--retries", type=int, default=6,
                    help="tries per question when the model is busy or times out")
    ap.add_argument("--retry-wait", type=float, default=60.0,
                    help="seconds to wait before trying again after a busy or timeout error")
    args = ap.parse_args()

    key = os.environ.get("GEMINI_API_KEY")
    if not key:
        sys.exit("Set GEMINI_API_KEY first (free key from https://aistudio.google.com).")

    if args.list_models:
        data = request(f"{API}/models?pageSize=200", key)
        for m in data.get("models", []):
            if "generateContent" in m.get("supportedGenerationMethods", []):
                print(m["name"].removeprefix("models/"), "-", m.get("displayName", ""))
        return
    if not args.model:
        sys.exit("Give --model (see --list-models).")

    out = ROOT / "_private" / "cross_family" / args.model
    if args.packets:
        folder = Path(args.packets)
        out = out / folder.name
        source = [(f.stem, f.read_text(encoding="utf-8")) for f in sorted(folder.glob("*.md"))]
    else:
        source = list(packets())
    out.mkdir(parents=True, exist_ok=True)
    todo = [(q, t) for q, t in source
            if not args.only or any(q.startswith(p) for p in args.only)]
    for n, (qid, text) in enumerate(todo, 1):
        dest = out / f"{qid}.md"
        if dest.exists() and not args.overwrite:
            print(f"[{n}/{len(todo)}] {qid}: exists, skipped")
            continue
        body = {"contents": [{"role": "user", "parts": [{"text": text}]}],
                "generationConfig": {"temperature": 0}}
        for attempt in range(args.retries):
            try:
                data = request(f"{API}/models/{args.model}:generateContent", key, body)
                break
            except urllib.error.HTTPError as err:
                detail = err.read().decode(errors="replace")[:1500]
                if "limit: 0" in detail:
                    sys.exit(f"{qid}: this model is not available on your plan (quota limit 0); "
                             "waiting will not help. Choose another model.")
                if err.code in (429, 500, 503) and attempt < args.retries - 1:
                    print(f"  HTTP {err.code} (busy), waiting {args.retry_wait:.0f} s, then trying again")
                    time.sleep(args.retry_wait)
                    continue
                sys.exit(f"{qid}: HTTP {err.code}: {detail}")
            except (TimeoutError, urllib.error.URLError) as err:
                if attempt < args.retries - 1:
                    print(f"  {type(err).__name__}, waiting {args.retry_wait:.0f} s, then trying again")
                    time.sleep(args.retry_wait)
                    continue
                sys.exit(f"{qid}: {err}")
        parts = data["candidates"][0]["content"].get("parts", [])
        reply = "".join(p.get("text", "") for p in parts if not p.get("thought"))
        version = data.get("modelVersion", args.model)
        dest.write_text(f"<!-- grader: {args.model} (modelVersion: {version}), "
                        f"{date.today()}, temperature 0 -->\n\n"
                        + reply.strip() + "\n", encoding="utf-8")
        print(f"[{n}/{len(todo)}] {qid}: saved")
        if n < len(todo):
            time.sleep(args.pause)


if __name__ == "__main__":
    main()
