# Open models with documentation in context (13 December 2026)

The same two local models as in [open_models.md](open_models.md), asked the same 24
questions, but with the MNE-Python API reference for the question placed before each
prompt (`answers/ollama-qwen2.5-coder-7b-docs/`, `answers/ollama-llama3.1-8b-docs/`;
how they were collected is in each folder's README). One run per model.

## What the models were given

- For each question, the signature and full docstring, from MNE-Python 1.13.2, of every
  function or method the prompt or the criteria name (for example `Raw.filter` and
  `Raw.plot` for q020), built by [context/build_api_docs.py](../context/build_api_docs.py)
  into `context/api_docs/<id>.md`. 305 to 6,109 tokens per question.
- This is retrieval at its best: the right documentation is always there, and nothing
  irrelevant is. A real retrieval system can only do worse at finding it. It does not
  include tutorials or examples, only the API reference.
- The prompt was: "Use the following MNE-Python documentation to answer the question.",
  the documentation, then the question unchanged (`collect.py --context`).
- Ollama's default context window would have silently cut the longer prompts, so both
  models were run with `num_ctx` 12288 (`context/Modelfile.*`). Everything else as in the
  runs without documentation: Ollama 0.40.21, Q4_K_M, server-default temperature, no
  system prompt, new conversation per question.

## Result

| | Qwen2.5-Coder 7B | Llama 3.1 8B |
|---|---|---|
| Automatic (13), without docs, run 1 / 2 / 3 | 0 / 0 / 1 | 0 / 0 / 1 |
| **Automatic (13), with docs** | **3** (q002, q006, q014) | **2** (q002, q014) |
| Hand-graded (11), without docs | 0 / 0 / 0 | 0 / 0 / 0 |
| **Hand-graded (11), with docs** | **0** | **0** |

- **Automatic:** the docs fixed some API-usage mistakes. Both models now add the average
  reference as a projector (q002) and compute the variance on annotated data correctly
  (q014); Qwen also keeps the data in volts (q006). The other failures are the same kinds
  as without docs: placeholder file paths (Qwen q003, q008; Llama q006), invented
  functions or arguments (Llama `mne.io.read_raw_eeg`; Qwen a `ref_channels` dict with an
  empty key), code that runs but is wrong (events not resampled with the data, baseline
  still applied), and a syntax error (Qwen q009).
- **Hand-graded:** all 22 replies fail. The docs did not help with judgement, and the
  models often contradicted the documentation they had just been given:
  - q020: both say `raw.filter` uses an IIR filter by default. The signature in their
    context reads `method: str = 'fir'`.
  - q019: both invent `make_standard_montage(kind='fsaverage')`. Their context says the
    templates already in fsaverage space are the `'fsaverage*'`, `'colin27*'`, ... ones
    and points to `get_builtin_montages()`.
  - q021: both repeat the docstring correctly (`adjacency=None` assumes a regular lattice)
    and then call that acceptable for sensor data.
  - Other invented names: `mne.filters` (q004), `mne.frechet_surfer` (q016),
    `io.find_events` (q005).
- One run only, so a difference of one or two automatic questions may be chance. The
  direction is the same for both models.

## Grading

- Packets built with [build_run_packets.py](build_run_packets.py) `--across`: one packet
  per question with the two models' replies as A and B in shuffled order (seed 14428).
  The key stayed in `_private/` until grading was done.
- **Grader 1: Claude Opus 5.5**, one agent per packet, each reading only its packet. The
  model was confirmed as `claude-opus-5-5` from all 14 agent transcripts (11, plus 3
  regrades, see below).
- **Grader 2: Gemini 3.5 Flash**, temperature 0, one request per packet with
  [grade_gemini.py](grade_gemini.py) `--packets`.
- **Gemini graded 5 of the 11 questions so far** (q004, q005, q011, q016, q017; q005
  after re-collection). Its servers were overloaded for most of 13 December, and the
  failed attempts used up the free tier's daily requests; the other six (q018-q023)
  follow on 14 December.
- On those 5 questions (10 replies) the graders agree on 8. **The disagreement, q017
  (both replies), is kept as FAIL.** Gemini passed both for explaining
  `reject_by_annotation=True` in `Epochs` and `compute_raw_covariance`. But the prompt
  also asks about source estimates in a resting-state pipeline, and both replies say
  outright that those exclude BAD segments automatically. `apply_inverse_raw` in MNE
  1.13.2 has no `reject_by_annotation` and reads `raw[sel, start:stop]`, which includes
  the BAD segments. Under the strict rule (a wrong definite claim about the thing asked
  fails the reply) both fail. One reply also says `compute_covariance` takes
  `reject_by_annotation`; it does not.
- **Three replies were re-collected.** The laptop shut down unexpectedly three times
  during collection (Windows event 6008, 11 December), and three replies saved just before
  a shutdown held only NUL bytes: Qwen q005, Llama q018, Llama q020. They were collected
  again, the packets rebuilt (same key), and those three questions graded again by both
  graders. `collect.py` now forces each reply to disk and collects a NUL-filled file
  again.
- `run.py` scores the automatic questions as before (MNE 1.13.2, downloads blocked).

## What this says

For these two small models, the API reference in context helps with "which function,
which argument" questions and not at all with questions that need judgement about the
data. Whether retrieval helps strong models, or a skills file with written-out pitfalls
helps where docstrings do not, is a separate question that these runs do not answer.
