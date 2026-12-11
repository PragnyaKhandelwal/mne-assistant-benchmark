# MNE assistant benchmark (experimental)

A small set of MNE-Python questions with checkable answers, for measuring how
often AI assistants get MNE analysis questions right, and whether
reviewed "skill" files improve them.

Discussion and context: https://github.com/mne-tools/mne-python/issues/14428

## How it works

Each question lives in `questions/<id>/`:

- `question.toml`: the prompt, sources, the MNE version it was written for,
  and grading criteria.
- `check.py` (runnable questions only): `setup()` builds small synthetic data
  (no dataset download needed) and `check(ns)` decides pass/fail after the
  answer's code has run.

Questions are either **runnable** (the code in the answer is executed and
checked automatically) or **manual** (a person grades the answer against the
criteria).

## Usage

Requires Python 3.11+. The published results were scored with MNE-Python 1.13.2.

```bash
pip install -r requirements.txt      # mne==1.13.2, plus scikit-learn for the ICA question
python run.py --prompts              # print prompts to paste into an assistant
python run.py answers/<name>         # score answers saved as answers/<name>/<id>.md
```

Paste each assistant reply unchanged into `answers/<name>/<id>.md`. Python
code blocks are extracted and run in a fresh subprocess. The runner never
calls a model API, so any assistant (hosted or local) can be tested.

`run.py` prints the MNE version it used and warns about development versions. Use a
released version: the first scoring of this pilot accidentally used a development
install, which changed results (see RESULTS.md). Deprecation warnings raised by an
answer's code are shown in the note but not scored.

### Testing a local or open-source model

`collect.py` sends every prompt, unchanged and in a new conversation, to a server with an
OpenAI-compatible chat API (Ollama, llama.cpp's `llama-server`, LM Studio, vLLM) and
saves the replies for `run.py`. It uses only the Python standard library and contacts
only the URL given (default: Ollama on this computer).

```bash
ollama pull <model>
python collect.py --model <model> --name ollama-<model>             # one run
python collect.py --model <model> --name ollama-<model> --runs 3    # run1/, run2/, run3/
python run.py answers/ollama-<model>                                # or .../run1 etc.
```

Reasoning that a model returns inside `<think>` tags is dropped, as a web interface would
hide it. Model size and quantization (from Ollama) and the settings used are written to
`answers/<name>/README.md`.

**With documentation in context.** `--context DIR` puts `DIR/<id>.md` before each prompt.
`context/build_api_docs.py` writes `context/api_docs/`: for each question, the MNE API
reference of every function named in its prompt or criteria, taken from the installed
(pinned) MNE. That is "oracle" retrieval, an upper bound rather than a realistic setup.
The prompts get long (up to about 6,500 tokens), and Ollama's default context window
truncates them silently, so use a variant with a larger window (`context/Modelfile.*`):

```bash
ollama create qwen2.5-coder-7b-12k -f context/Modelfile.qwen2.5-coder-7b-12k
python collect.py --model qwen2.5-coder-7b-12k --name ollama-qwen2.5-coder-7b-docs --context context/api_docs
```

### Selecting the code to run

Replies often contain several code blocks: the answer, optional extras, alternatives,
or later steps. Running all of them in sequence can break a correct answer. When that
happens, save the reply unchanged as `<id>.md` and put the code the reply itself
presents as its main or recommended answer in `<id>.code.py` next to it; the runner
uses that file instead. Never change statements inside the selected code (restoring
line breaks lost when copying is fine), and note each selection in that assistant's
`README.md`.

`answers/reference/` holds correct answers and `answers/naive/` common
mistakes; together they check that the checks themselves work.

## Status and results

Pilot, run in November 2026 against three free assistants (Gemini Flash Lite,
Claude Sonnet 5.5, ChatGPT free), one attempt per question. The main findings are failure
patterns shared by the assistants (for example, none answered the `mean_flip` question,
and each used a non-existent MNE argument or function at least once), not a ranking:
score differences are within run-to-run variation.

**Correction (30 November 2026):** the first version of the results was scored against a
development version of MNE-Python instead of 1.13. This made answers using the deprecated
montage names `standard_1020`/`standard_1005` fail, although they still work in 1.13. The
results have been re-scored with MNE 1.13.2, and the montage finding is withdrawn. Details
are in RESULTS.md.

**Next steps**, following maintainer feedback in #14428: test open-source models that can
run locally, test OSA, grade across models, and open small documentation PRs.

Three documentation PRs based on these findings are merged
([#14621](https://github.com/mne-tools/mne-python/pull/14621),
[#14628](https://github.com/mne-tools/mne-python/pull/14628),
[#14629](https://github.com/mne-tools/mne-python/pull/14629)); see doc_findings.md.

**Hand grades:** the hand-graded questions are provisional. Two blind model graders were
used (Claude Opus 5.5, which changed two grades, and Gemini 3.5 Flash from another model
family, which changed none; see RESULTS.md). No person has reviewed them yet. If you know MNE, blind grades are still welcome: [GRADING.md](GRADING.md).

Findings, scores, decisions that affected scores, and limitations: [RESULTS.md](RESULTS.md).
Documentation pages the failures point to: [doc_findings.md](doc_findings.md).
Issues found in the questions themselves: [NOTES.md](NOTES.md).

Questions are drawn from MNE documentation, GitHub discussions and the MNE Forum
(paraphrased, with links to the source threads). Forum text itself is not stored here.

## How this was built

The questions, checks and scoring scripts were drafted with help from Claude Code,
and the hand grades were suggested by it. Because Claude is also one of the assistants
tested, every decision that affected scores is listed in RESULTS.md, and the hand grades
are open for blind, independent grading, by people or by other models.

## License

BSD-3-Clause, see `LICENSE`.
