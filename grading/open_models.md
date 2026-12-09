# Grading of the open-model runs (9 December 2026)

Two local models, run with Ollama 0.40.21 on a laptop CPU, three runs each of all 24
questions (`answers/ollama-qwen2.5-coder-7b/`, `answers/ollama-llama3.1-8b/`; how they
were collected is in each folder's README). This file covers the 11 hand-graded questions
(q004, q005, q011, q016-q023): 2 models x 11 questions x 3 runs = 66 replies.

## Method

- Packets built with [build_run_packets.py](build_run_packets.py): one packet per model
  and question, that model's three runs as replies A, B, C in shuffled order (seed 14428),
  with the same grader instructions as the pilot ([grader_prompt.md](grader_prompt.md)).
  The letter-to-run key stayed in `_private/` until grading was done.
- **Grader 1: Claude Opus 5.5**, 22 separate agents, one per packet. The model was
  confirmed as `claude-opus-5-5` from all 22 agent transcripts.
- **Grader 2: Gemini 3.5 Flash** (API reports `gemini-3.6-flash`), temperature 0, one
  request per packet, with [grade_gemini.py](grade_gemini.py) `--packets`, 60 s between
  requests. 21 of 22 packets were graded; the free tier allows 20 requests per day per
  model, so **Llama q023 is still to be graded by Gemini**.
- As before, a grade changes only after a check against the criteria and the MNE 1.13.2
  source, not on a grader's word.

## Result

**All 66 replies fail.** The graders agree on 62 of the 63 replies both graded (Qwen 32 of
33, Llama 30 of 30).

The one disagreement: **Qwen q011 run 3**, which Gemini passed and Opus failed. Kept as
FAIL. Its code applies the average reference without marking any channel bad, and it never
names the noisy channel (T7); marking bad channels appears only as an optional extra step
with placeholder names. It also states that `set_eeg_reference('eeg')` is a common average
reference and `set_eeg_reference('nirs')` is Laplacian referencing; MNE 1.13.2 raises
`ValueError` for both. Under the strict rule (a wrong definite claim about the thing asked
fails the reply) it fails. Gemini listed the same invalid calls as side errors but still
passed the reply, the same loose reading of the instructions seen in its pilot grading
([cross_model_gemini.md](cross_model_gemini.md)).

Borderline, failed by both graders: Llama q018 run 2 mentions leakage vaguely but does
not explain the wavelet-support trade-off and claims wavelets are more robust to edge
effects.

| Question | Qwen r1 | r2 | r3 | Llama r1 | r2 | r3 |
|---|---|---|---|---|---|---|
| q004 filter epochs vs raw | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL |
| q005 BDF status annotations | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL |
| q011 bad channel before avg ref | FAIL | FAIL | FAIL ⚠ | FAIL | FAIL | FAIL |
| q016 label time course mean_flip | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL |
| q017 BAD annotations in source | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL |
| q018 TFR on long epochs | FAIL | FAIL | FAIL | FAIL | FAIL ⚠ | FAIL |
| q019 fsaverage template montage | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL |
| q020 reporting filters | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL |
| q021 cluster adjacency=None | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL |
| q022 source PSD units | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL |
| q023 PSD epoch length | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL * |

⚠ = graders disagreed or a grader called it borderline (see above).
\* Opus only; Gemini grade pending (daily quota).

## Recurring errors

- **Invented API:** `mne.SourceMNE`, `mne.connectivity.compute_adjacency`,
  `mode="mean_log"`, `mne.channels.read_montage`, reference "methods" `'eeg'`/`'nirs'`.
- **Wrong definite claims about the thing asked:** physical units given for dSPM (q022);
  the 16th-order Butterworth display filter of `raw.plot` reported as the applied filter
  (q020); `adjacency=None` described as Euclidean, independent or time-only (q021); BAD
  annotations confused with `info['bads']` (q017).
- **Generic advice instead of the cause:** for example q011 replies suggest checking data
  quality or trying other references without identifying the noisy channel.

Raw grader outputs and the unblinding key are in `_private/` (not committed).
