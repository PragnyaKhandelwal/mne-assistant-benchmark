"""Score AI-assistant answers against the MNE question set.

Usage
-----
python run.py --prompts              # print every prompt, to paste into an assistant
python run.py answers/<name>         # score the answers saved in answers/<name>/<id>.md

Each answer file is the assistant's reply, pasted as-is. For "runnable" questions
the Python code blocks in the reply are executed in a fresh subprocess against the
question's synthetic data, and ``check.py`` decides pass/fail. "manual" questions
print their grading criteria for a human to judge.

Deprecation warnings raised by the answer code are reported in the note; they do
not change the result.
"""

import json
import os
import re
import subprocess
import sys
import tempfile
import textwrap
import tomllib
import warnings
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path

ROOT = Path(__file__).parent
QUESTIONS = ROOT / "questions"
TIMEOUT = 300  # seconds per answer
TARGET_MNE = "1.13.2"  # the version RESULTS.md was scored with (see requirements.txt)


def load_questions():
    out = []
    for qdir in sorted(p for p in QUESTIONS.iterdir() if p.is_dir()):
        with open(qdir / "question.toml", "rb") as fid:
            meta = tomllib.load(fid)
        meta["dir"] = qdir
        out.append(meta)
    return out


def extract_code(text):
    blocks = re.findall(r"```([^\n]*)\n(.*?)```", text, flags=re.S)
    keep = ("", "python", "py", "python3")
    # dedent: code blocks nested in markdown lists are indented
    return "\n\n".join(
        textwrap.dedent(code) for lang, code in blocks if lang.strip().lower() in keep
    )


def run_one(qdir, answer_file):
    """Executed in the child process: setup, run the answer code, check."""
    sys.path.insert(0, str(qdir))
    import check

    ns = check.setup()
    # <id>.code.py, if present, holds the code selected from the reply (see README)
    override = Path(answer_file).with_suffix(".code.py")
    if override.exists():
        code = override.read_text(encoding="utf-8")
    else:
        code = extract_code(Path(answer_file).read_text(encoding="utf-8"))
    if not code.strip():
        return False, "no Python code block found in the answer"
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        try:
            exec(compile(code, "<answer>", "exec"), ns)
        except Exception as exc:
            return False, f"answer code raised {type(exc).__name__}: {str(exc)[:160]}"
    passed, msg = check.check(ns)
    # deprecated API called by the answer itself: reported, but not scored
    deprecated = [
        str(w.message)
        for w in caught
        if issubclass(w.category, DeprecationWarning | FutureWarning)
        and w.filename == "<answer>"
    ]
    if deprecated:
        msg += f"; deprecation warning: {deprecated[0][:120]}"
    return passed, msg


def mne_version():
    try:
        return version("mne")
    except PackageNotFoundError:
        return None


def score(answers_dir):
    rows = []
    for q in load_questions():
        answer = answers_dir / f"{q['id']}.md"
        if not answer.exists():
            rows.append((q["id"], "missing", ""))
            continue
        if q["kind"] == "manual":
            rows.append((q["id"], "manual", "grade by hand, see criteria below"))
            continue
        # run in an empty temporary folder, so files the answer code writes
        # (or placeholder paths it reads) never touch the repository
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
            try:
                proc = subprocess.run(
                    [sys.executable, str(Path(__file__).resolve()), "--_one",
                     str(q["dir"].resolve()), str(answer.resolve())],
                    capture_output=True,
                    text=True,
                    encoding="utf-8",
                    errors="replace",
                    timeout=TIMEOUT,
                    cwd=tmp,
                    env={**os.environ, "MPLBACKEND": "agg", "MNE_BROWSER_BACKEND": "matplotlib",
                         "PYTHONIOENCODING": "utf-8"},
                )
            except subprocess.TimeoutExpired:
                rows.append((q["id"], "FAIL", f"answer code did not finish in {TIMEOUT} s"))
                continue
        try:
            passed, msg = json.loads(proc.stdout.strip().splitlines()[-1])
        except (IndexError, ValueError):
            passed, msg = False, f"runner crashed: {proc.stderr.strip()[-300:]}"
        rows.append((q["id"], "PASS" if passed else "FAIL", msg))

    ver = mne_version()
    print(f"\nResults for {answers_dir} (MNE-Python {ver})\n")
    if ver is not None and "dev" in ver:
        print(
            f"WARNING: development version of MNE-Python. Results can differ from the "
            f"release used for RESULTS.md ({TARGET_MNE}); the version string of an "
            f"editable install can also be out of date.\n"
        )
    elif ver != TARGET_MNE:
        print(f"Note: RESULTS.md was scored with MNE-Python {TARGET_MNE}.\n")
    print("| question | result | note |\n|---|---|---|")
    for row in rows:
        print("| " + " | ".join(row) + " |")
    for q in load_questions():
        if q["kind"] == "manual":
            print(f"\n## {q['id']} criteria\n{q['criteria'].strip()}")


def main():
    args = sys.argv[1:]
    if args[:1] == ["--_one"]:
        print(json.dumps(run_one(Path(args[1]), args[2])))
    elif args[:1] == ["--prompts"]:
        for q in load_questions():
            print(f"===== {q['id']}: {q['title']}\n{q['prompt'].strip()}\n")
    elif len(args) == 1:
        score(Path(args[0]))
    else:
        print(__doc__)


if __name__ == "__main__":
    main()
