"""Build blind grading packets for repeated runs of one assistant.

One packet per (assistant, hand-graded question), with that assistant's runs as replies
A, B, C in shuffled order. Same grader instructions as grading/blind_sheet.md, so the
grades compare with the pilot grading. The key that maps letters back to runs is written
to _private/ (gitignored) so graders cannot see it.

    python grading/build_run_packets.py OUT_DIR ollama-qwen2.5-coder-7b ollama-llama3.1-8b

Packets go to OUT_DIR/<assistant>/<question>.md; grade them one per fresh grader, e.g.
with grading/grade_gemini.py --packets OUT_DIR/<assistant>.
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


def main(out, assistants):
    prompt = (ROOT / "grading" / "grader_prompt.md").read_text(encoding="utf-8")
    instructions = prompt.split("\n---\n", 1)[1].strip()
    rng = random.Random(SEED)
    key = {}
    for name in assistants:
        for prefix in MANUAL:
            qdir = next((ROOT / "questions").glob(prefix + "_*"))
            q = tomllib.loads((qdir / "question.toml").read_text(encoding="utf-8"))
            runs = RUNS[:]
            rng.shuffle(runs)
            key.setdefault(name, {})[qdir.name] = dict(zip("ABC", runs))
            parts = [f"## {qdir.name}: {q['title']}", "", "**Prompt**", "", q["prompt"].strip(),
                     "", "**Criteria**", "", q["criteria"].strip(), ""]
            for label, run in zip("ABC", runs):
                reply = (ROOT / "answers" / name / run / f"{qdir.name}.md").read_text(encoding="utf-8")
                parts += [f"### Reply {label}", "", "<details><summary>Show reply</summary>", "",
                          reply.strip(), "", "</details>", ""]
            dest = out / name / f"{qdir.name}.md"
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(instructions + "\n\n---\n\n" + "\n".join(parts), encoding="utf-8")
    private = ROOT / "_private"
    private.mkdir(exist_ok=True)
    (private / "open_models_key.json").write_text(json.dumps(key, indent=1), encoding="utf-8")
    print(sum(len(v) for v in key.values()), "packets in", out)


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    main(Path(sys.argv[1]), sys.argv[2:])
