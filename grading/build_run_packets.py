"""Build blind grading packets for the hand-graded questions.

Two layouts, both with the same grader instructions as grading/blind_sheet.md, so the
grades compare with the pilot grading. Replies are labelled A, B, C, ... in shuffled
order; the key that maps letters back to answers is written to _private/ (gitignored)
so graders cannot see it.

Repeated runs of one assistant (answers/<name>/run1..run3): one packet per assistant
and question, key in _private/open_models_key.json.

    python grading/build_run_packets.py OUT_DIR ollama-qwen2.5-coder-7b ollama-llama3.1-8b

Single answers of several assistants (answers/<name>/<id>.md): one packet per question
with one reply from each, key in _private/<OUT_DIR name>_key.json.

    python grading/build_run_packets.py --across OUT_DIR ollama-qwen2.5-coder-7b-docs ollama-llama3.1-8b-docs

Grade each packet with a fresh grader, e.g. grading/grade_gemini.py --packets <folder>.
"""

import json
import random
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MANUAL = ["q004", "q005", "q011", "q016", "q017", "q018", "q019", "q020", "q021", "q022", "q023"]
RUNS = ["run1", "run2", "run3"]
SEED = 14428


def instructions(labels="ABC"):
    """The grader instructions, with the reply labels and table rows matching `labels`."""
    prompt = (ROOT / "grading" / "grader_prompt.md").read_text(encoding="utf-8")
    text = prompt.split("\n---\n", 1)[1].strip()
    if labels != "ABC":
        text = text.replace("(A, B, C)", "(" + ", ".join(labels) + ")")
        rows = "\n".join(f"| {x} | PASS or FAIL | ... |" for x in labels)
        text = text.replace("| A | PASS or FAIL | ... |\n| B | PASS or FAIL | ... |\n"
                            "| C | PASS or FAIL | ... |", rows)
    return text


def questions():
    for prefix in MANUAL:
        qdir = next((ROOT / "questions").glob(prefix + "_*"))
        yield qdir.name, tomllib.loads((qdir / "question.toml").read_text(encoding="utf-8"))


def write_packet(dest, qid, q, replies):
    """replies: (label, path of the answer file) pairs, in the order shown."""
    parts = [f"## {qid}: {q['title']}", "", "**Prompt**", "", q["prompt"].strip(),
             "", "**Criteria**", "", q["criteria"].strip(), ""]
    for label, path in replies:
        parts += [f"### Reply {label}", "", "<details><summary>Show reply</summary>", "",
                  path.read_text(encoding="utf-8").strip(), "", "</details>", ""]
    dest.parent.mkdir(parents=True, exist_ok=True)
    labels = "".join(label for label, _ in replies)
    dest.write_text(instructions(labels) + "\n\n---\n\n" + "\n".join(parts), encoding="utf-8")


def save_key(name, key):
    private = ROOT / "_private"
    private.mkdir(exist_ok=True)
    (private / name).write_text(json.dumps(key, indent=1), encoding="utf-8")


def by_runs(out, assistants):
    rng = random.Random(SEED)
    key = {}
    for name in assistants:
        for qid, q in questions():
            runs = RUNS[:]
            rng.shuffle(runs)
            key.setdefault(name, {})[qid] = dict(zip("ABC", runs))
            replies = [(label, ROOT / "answers" / name / run / f"{qid}.md")
                       for label, run in zip("ABC", runs)]
            write_packet(out / name / f"{qid}.md", qid, q, replies)
    save_key("open_models_key.json", key)
    print(sum(len(v) for v in key.values()), "packets in", out)


def across(out, assistants):
    rng = random.Random(SEED)
    key = {}
    for qid, q in questions():
        names = list(assistants)
        rng.shuffle(names)
        # an assistant with no reply to this question is left out (it fails anyway)
        missing = [n for n in names if not (ROOT / "answers" / n / f"{qid}.md").exists()]
        if missing:
            print(f"{qid}: no reply from {', '.join(missing)}")
        names = [n for n in names if n not in missing]
        letters = "ABCDEFGHIJ"[: len(names)]
        key[qid] = dict(zip(letters, names))
        replies = [(label, ROOT / "answers" / name / f"{qid}.md")
                   for label, name in zip(letters, names)]
        write_packet(out / f"{qid}.md", qid, q, replies)
    save_key(f"{out.name}_key.json", key)
    print(len(key), "packets in", out)


if __name__ == "__main__":
    args = sys.argv[1:]
    mode = by_runs
    if args[:1] == ["--across"]:
        mode, args = across, args[1:]
    if len(args) < 2:
        sys.exit(__doc__)
    mode(Path(args[0]), args[1:])
