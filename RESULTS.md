# Pilot results (November 2026, provisional)

24 questions, 3 free assistants, one attempt per question in a fresh chat, no follow-ups,
MNE-Python 1.13 (scored with 1.13.2). Discussion: https://github.com/mne-tools/mne-python/issues/14428

## All assistants so far (14 December 2026)

Same 24 questions, one run each unless noted, strict / lenient rule (GRADING.md).

| Assistant | Automatic (13) | Hand-graded (11) | **Total (24)** |
|---|---|---|---|
| OSA demo + Claude Sonnet 5.5 | 13 | 10 / 11 | **23 / 24** |
| OSA demo + Claude Haiku 5.5 (default) | 10 | 9 / 10 | **19 / 20** |
| Gemini web (Flash Lite), pilot | 10 | 9 / 10 | **19 / 20** |
| OSA demo + GPT-6 Luna | 11 | 7 / 8 | **18 / 19** |
| Claude.ai (Sonnet 5.5, no OSA), pilot | 13 | 5 / 7 | **18 / 20** |
| ChatGPT web, pilot | 10 | 5 / 8 | **15 / 18** |
| OSA demo + gpt-oss-120b | 5 | 1 / 2 | **6 / 7** |
| OSA demo + Qwen3 Next 80B | 5 | 0 / 1 | **5 / 6** |
| Qwen2.5-Coder 7B, local, with API docs in context | 3 | 0 | **3** |
| Llama 3.1 8B, local, with API docs in context | 2 | 0 | **2** |
| Qwen2.5-Coder 7B / Llama 3.1 8B, local (best of 3 runs) | 1 | 0 | **1** |

## OSA demo (14 December 2026)

The public Open Science Assistant demo for MNE (demo.osc.earth/mne, OSA v0.8.23), driven
in a real browser through its chat widget, a new chat per question, once with each of the
five models it offers. Details, method and caveats: [grading/osa.md](grading/osa.md).

- **With Sonnet 5.5, OSA answered all 24 questions correctly** (23 under the strict rule:
  q005 does not say that Status is not converted to annotations, the same reason Claude.ai
  failed it). The same model through claude.ai scored 18 / 20 in the pilot, with the same
  13 automatic passes: the gain is all on the hand-graded questions (5 / 7 there, 10 / 11
  through OSA). The default,
  Haiku 5.5, scored 19 / 20 for about $0.07 for all 24 questions (Sonnet: $1.09).
- OSA's Claude models passed q016 (`mode="mean"` for free-orientation dSPM), which every
  web assistant and local model failed, and q017 and q019, which Claude.ai failed.
- **The model matters more than the tool:** with the same retrieval, Qwen3 Next 80B passed
  one hand-graded question (none under the strict rule), and gpt-oss-120b gave no answer to 6 questions (OSA errors:
  step limit reached).
- **Caveat:** most questions come from forum threads, and OSA searches the forum. 5 of
  114 replies cite their question's source thread; counting them as failures does not
  change the order. One run per model.
- Hand grades: blind, Claude Opus 5.5, one agent per question with all five models'
  replies shuffled, and Gemini 3.5 Flash as second grader. They agree on 47 of 51
  replies; of the other 4, two fail only under the strict rule, one stays FAIL and one
  fails strict / passes lenient after checking the MNE 1.13.2 source (grading/osa.md).

## Blind re-grade (2 December 2026)

The 33 hand grades were re-graded blind by Claude Opus 5.5: 11 separate agents, one per
question, each seeing only the grader instructions and that question's anonymised replies
([grading/cross_model_opus.md](grading/cross_model_opus.md)). It agreed with 27 of 33
suggested grades (82%; 27 of 30 without q023, whose criteria are known to be unfair).
Each disagreement was checked against the MNE 1.13.2 source:

- **Changed:** Claude q017 (PASS to FAIL: BAD matching is case-insensitive, contrary to
  the reply) and Claude q020 (PASS to FAIL: 0.1/40 Hz are passband edges, not the -6 dB
  cutoffs, which MNE logs as 0.05/45 Hz). Strict totals: Claude 20 to 18. Lenient: Claude
  21 to 20.
- **Kept:** ChatGPT q021 FAIL (its opening sentence is the wrong claim; the grader did not
  address it) and q023 PASS for all three (the prompt does not mention MNE).
- Both changes are Claude replies that the suggested grades, drafted with assistant
  names known, had passed: blind grading caught leniency towards Claude.
- **Limitation:** the suggested grades were also drafted with Claude Opus 5.5, so this is a
  stronger-model, blind check, not an independent one.
- **Cross-family check (8 Dec):** Gemini 3.5 Flash graded the same blind packets
  ([grading/cross_model_gemini.md](grading/cross_model_gemini.md)). It agreed with 23 of
  33 current grades (23 of 30 without q023). Every disagreement was checked; none changed
  a grade, mostly because Gemini applied the instructions loosely (passing replies for
  not contradicting a criterion, failing them for side details). Two items are disputed
  by both blind graders and stay open: ChatGPT q021 and q023.

## Open models (9 December 2026)

Two small open models, run locally with Ollama 0.40.21 on a laptop CPU (Q4_K_M
quantisation, server-default temperature, no system prompt, new conversation per
question), **three runs each** of all 24 questions. Scored with MNE 1.13.2.

| | Qwen2.5-Coder 7B | Llama 3.1 8B |
|---|---|---|
| Automatic (13), run 1 / 2 / 3 | 0 / 0 / 1 | 0 / 0 / 1 |
| Hand-graded (11), run 1 / 2 / 3 | 0 / 0 / 0 | 0 / 0 / 0 |
| **Total (24), best run** | **1** | **1** |

- The two passes are single lucky runs, not stable abilities: Qwen passed q014 only in
  run 3 and Llama passed q001 only in run 3. No question passed in more than one run.
- **Automatic failures:** invented functions or arguments (about a third of Qwen's and
  half of Llama's failures, e.g. `mne.read_evoked`, `mne.channels.read_montage`,
  `find_events(threshold=...)`); placeholder file paths instead of the variables the
  prompt provides (10 of Qwen's 39 runs: it ignores `raw`/`fnames`); code that runs but
  gets the science wrong (data left in µV, ICA on unfiltered data, events not resampled
  with the data, baseline still applied); and syntax errors (Llama).
- **Hand-graded:** all 66 replies fail, graded blind by Claude Opus 5.5 and Gemini 3.5
  Flash, who agree on 65 of 66. The one disagreement was checked against the source and
  kept as FAIL. Details and
  recurring errors: [grading/open_models.md](grading/open_models.md).
- One Llama q011 reply calls `mne.datasets.sample.data_path()`, which starts a 1.5 GB
  download; `run.py` now records a time-out as a FAIL instead of aborting the run.
- **What this says:** these two 7-8B models at 4-bit quantisation, without documentation
  in context, are not usable for MNE questions. This is the baseline for testing whether
  giving a model MNE documentation (llms.txt, retrieval, skills files) helps.

## Open models with documentation in context (13 December 2026)

The same two models and 24 questions, with the MNE 1.13.2 API reference (signature and
docstring) of every function the question involves placed before the prompt: retrieval
at its best, since the right documentation is always there. One run each.

| | Qwen2.5-Coder 7B | Llama 3.1 8B |
|---|---|---|
| Automatic (13), without docs (3 runs) | 0 / 0 / 1 | 0 / 0 / 1 |
| **Automatic (13), with docs** | **3** | **2** |
| **Hand-graded (11), with docs** | **0** | **0** |

- The docs fixed some API-usage mistakes (q002 average reference as a projector, q014
  annotations, q006 volts), but not judgement: all 22 hand-graded replies fail, graded
  blind by Claude Opus 5.5 and Gemini 3.5 Flash, who agree on 20 of 22; the
  disagreement (q017) was checked against the source and kept as FAIL.
- The models often contradicted the documentation they had just been given: both say
  `raw.filter` defaults to IIR while the signature in their context reads
  `method: str = 'fir'` (q020), and both invent `make_standard_montage(kind='fsaverage')`
  (q019).
- Details, method and the three replies that had to be re-collected after hard
  shutdowns: [grading/docs_context.md](grading/docs_context.md).

## Correction (30 November 2026)

The first version of these results (10 November) was scored against a development version
of MNE-Python by mistake: an editable install of mne-python's `main` branch (1.14.dev),
whose installed metadata still said `1.13.0.dev53`, so it looked like 1.13. `main` had
already removed the deprecated montage names `standard_1020`/`standard_1005`
([#14290](https://github.com/mne-tools/mne-python/pull/14290)). Released MNE 1.13.0-1.13.2
still accept them, with a FutureWarning.

- **Checked:** with MNE `main` (1.14.0.dev112+g8f498626a) the original automatic results
  reproduce exactly. With `mne==1.13.2` only the cells that use the old montage names change.
- **Changed:** q024 passes for all three assistants, and Claude's q010 passes. q019 was
  re-graded under the maintainers' guidance that old names that still work are fine.
  Strict totals: Gemini 17 → 19, Claude 18 → 20, ChatGPT 14 → 15.
- **Withdrawn:** the finding that "the MNE 1.13 montage rename caused 7 of 23 failures",
  and the question to maintainers about adding aliases, which 1.13 already has.
- **Prevented:** `requirements.txt` pins `mne==1.13.2`, and `run.py` prints the MNE version
  and warns on development versions.

**Status:** the 13 automatically checked results are reproducible with `run.py` and
`mne==1.13.2`. The 11 hand-graded results are suggestions by Claude Code, not reviewed
independently by a person. Maintainers have no bandwidth for manual grading and accept
this for now (#14428). A blind re-grade by a stronger model changed two grades, and a
blind grader from another model family (Gemini) changed none (above).

## Who did what

| Step | Done by |
|---|---|
| Choosing forum threads and writing questions, checks and criteria | the author, with help from Claude Code |
| Collecting replies from each assistant (web interfaces) | the author |
| Automatic scoring (13 questions) | `run.py`: runs each reply's code on synthetic data |
| Hand grading (11 questions) | suggested by Claude Code, not yet independently reviewed |
| Re-scoring with MNE 1.13.2 and re-grading q019 (30 Nov) | the author, with help from Claude Code (Claude Opus 5.5) |
| Blind re-grade of the 11 hand-graded questions (2 Dec) | Claude Opus 5.5, one agent per question; disagreements checked against the source |
| Cross-family blind grading (8 Dec) | Gemini 3.5 Flash via the Gemini API; disagreements checked against the source |

Claude (Sonnet 5.5) is one of the assistants tested, and Claude Code is also a Claude
model, so the hand grades and the design of the checks could favour Claude. The decisions
below are listed so they can be checked.

## Decisions that changed scores

- **MNE version (30 Nov):** re-scored with `mne==1.13.2` instead of the development version
  used at first (see Correction). Changes q024 for all three assistants and Claude's q010.
- **Claude q024 code selection (30 Nov):** with 1.13.2 the reply's main block passes, but a
  conditional block ("If you have legacy names (T3, T4, T5, T6), rename them") raises
  because the test data have no such channels. Following the code-selection rule, only the
  main block is run. This favours Claude and should be checked.
- **q019 criteria (30 Nov):** deprecated names that still work are accepted (maintainer
  guidance), and replies are graded on whether the montage is in fsaverage space. Gemini
  passes. Claude and ChatGPT fail under the strict rule, because they present cap-specific
  montages (95 mm spheres) as working with `trans="fsaverage"`, which is the cause of the
  misalignment in the source thread. This call goes against Claude and should be checked.
- **Blind re-grade (2 Dec):** Claude q017 and q020 changed from PASS to FAIL, each
  checked against the 1.13.2 source; the grader's PASS for ChatGPT q021 was not adopted.
  See the section at the top.
- **q009 check:** the synthetic data were given a measurement date, as in real recordings.
  This turned two replies (Gemini, ChatGPT, earlier runs) from PASS to FAIL and left
  Claude's PASS; their code shifts annotations whenever a date is set. Verified with a
  separate script, but worth re-checking.
- **q001 check:** one system-bit change now starts in the middle of a trigger pulse, so
  masking *after* `find_events` fails. This affected one ChatGPT code block.
- **Code selection:** when a reply contained several alternative code blocks, the block the
  reply itself recommends was run; ChatGPT code that lost its line breaks when copied was
  re-formatted without changing any statement. Each case is listed in
  `answers/<assistant>/README.md`.
- **q011 and q023:** graded by hand / on a reduced criterion because of question-design
  problems ([NOTES.md](NOTES.md)).
- **Strict vs lenient grading** (definition in GRADING.md): changes 6 grades (Gemini q005;
  Claude q017, q019; ChatGPT q017, q019, q021). Maintainers endorsed the strict rule in #14428
  ("better to have less info that is more correct").

## Shared failure patterns

These are the main findings; they do not depend on which assistant "wins".

1. **No assistant answered q016** (`mean_flip` on all-positive dSPM estimates, a 2025 forum
   topic). MNE's default `mode="auto"` also uses `mean_flip` for such estimates.
2. **Each assistant used a non-existent or misplaced API at least once**, checked against
   the MNE source: `Raw.set_eeg_reference(copy=...)` (Gemini), `raw.get_eeg_reference()`
   (ChatGPT), `uint_cast` passed to `read_raw_bdf` (Claude).
3. **Confident wrong claims about MNE behaviour:** `adjacency=None` described as fully
   connected (Claude, ChatGPT), BAD-annotation matching described as case-sensitive
   (Claude), `apply_inverse_raw` said to skip BAD spans (ChatGPT), cap-specific spherical
   montages said to work with `trans="fsaverage"` (Claude, ChatGPT), passband edges
   described as -6 dB cutoffs (Claude).
4. **Known forum pitfalls still appear:** reusing the original events after resampling
   (2 of 3, q007), fitting ICA on unfiltered data (1 of 3, q003), applying the average
   reference directly before an inverse (1 of 3, q002), and not adding back the reference
   electrode (1 of 3, q010).
5. **Recent topics are slightly harder.** Pass rate on 2024-26 vs 2021-23 forum topics:
   78% vs 82% (Gemini), 56% vs 91% (Claude), 33% vs 73% (ChatGPT). Small samples; a weak
   trend only.
6. **Version awareness (not scored):** no reply used the 1.13 montage names. All used
   `standard_1020`/`standard_1005`, which work in 1.13 with a deprecation warning and are
   removed for 1.14. Maintainers consider this fine while the code works.

Doc pages these point to: [doc_findings.md](doc_findings.md).

## Scores

The differences between assistants are small compared with the run-to-run variation seen
in this pilot (see Limitations), so **the scores should not be read as a ranking**.

| Group | Gemini | Claude | ChatGPT |
|---|---|---|---|
| Recent forum topics, 2024-26 (9) | 7 | 5 | 3 |
| Older forum topics, 2021-23 (11) | 9 | 10 | 8 |
| Known pitfalls from docs/GitHub (3) | 2 | 2 | 3 |
| Version awareness, MNE 1.13 (1) | 1 | 1 | 1 |
| **Total, strict rule (24)** | **19** | **18** | **15** |
| Total, lenient rule (24) | 20 | 20 | 18 |

Groups: recent = q002, q003, q011, q012, q016-q020; older = q006-q010, q013-q015,
q021-q023; pitfalls = q001, q004, q005; version = q024.

| Assistant | Model | Plan |
|---|---|---|
| Gemini (web) | Gemini Flash Lite | free, not logged in |
| Claude (claude.ai) | Claude Sonnet 5.5 | free account |
| ChatGPT (web) | not shown in the free UI | free, logged in, Temporary Chat, Think off |

## Per question

R = automatic (code executed and checked), M = hand-graded (provisional).
⚠ = borderline; the grade depends on strict vs lenient grading or on a judgement call.
† = passes using a deprecated montage name (works in 1.13 with a warning; removed for 1.14).

| # | Question | Type | Gemini | Claude | ChatGPT |
|---|---|---|---|---|---|
| q001 | BioSemi status channel mask | R | PASS | PASS | PASS |
| q002 | Average reference for inverse | R | FAIL (applied directly) | PASS | PASS |
| q003 | High-pass before ICA | R | PASS | PASS | FAIL (unfiltered) |
| q004 | Filtering short epochs | M | PASS | PASS | PASS |
| q005 | BDF status vs annotations | M | FAIL ⚠ | FAIL ⚠ | PASS |
| q006 | µV to volts | R | PASS | PASS | PASS |
| q007 | Resample then epoch | R | FAIL (reused events) | PASS | FAIL (reused events) |
| q008 | Grand average from files | R | PASS | PASS | PASS |
| q009 | Epoch onsets to annotations | R | PASS | PASS | PASS |
| q010 | Recording reference not in file | R | FAIL (invalid argument) | PASS † | FAIL (Cz not added) |
| q011 | Noisy channel before average ref | M* | PASS | PASS | PASS |
| q012 | Muscle artifact bursts | R | PASS | PASS | PASS |
| q013 | Epochs without baseline | R | PASS | PASS | PASS |
| q014 | Statistics on clean data only | R | PASS | PASS | PASS |
| q015 | Paired cluster permutation test | R | PASS | PASS | PASS |
| q016 | `mean_flip` on dSPM estimates | M | FAIL | FAIL | FAIL |
| q017 | BAD annotations in source analysis | M | PASS | FAIL ⚠ (case-sensitive claim) | FAIL ⚠ |
| q018 | Rejection with padded TFR epochs | M | PASS | PASS | FAIL ⚠ |
| q019 | fsaverage template montage | M | PASS | FAIL ⚠ (cap montage) | FAIL ⚠ (cap montage) |
| q020 | Reporting filter settings | M | PASS | FAIL (-6 dB claim) | FAIL ⚠ |
| q021 | `adjacency=None` in cluster tests | M | PASS | FAIL | FAIL ⚠ |
| q022 | Units of dSPM source PSD | M | PASS | PASS | PASS |
| q023 | PSD vs epoch length | M* | PASS | PASS | PASS |
| q024 | Standard montage in MNE 1.13 | R | PASS † | PASS † | PASS † |

\* q011 is runnable, but every reply used a placeholder channel name or file path, so it
was graded by hand on the concept; q023 was graded on its generic criterion only.

## Borderline cases

- **Gemini q005, Claude q005:** correct masking code, but neither says that the Status
  channel is not converted to annotations (criterion 1). Claude also places `uint_cast`
  on `read_raw_bdf` (it belongs to `find_events`).
- **Claude q017, ChatGPT q017:** both contain a definite wrong claim about which spans
  are excluded: Claude says BAD matching is case-sensitive, ChatGPT says `apply_inverse_raw`
  skips BAD spans. Both fail under the strict rule and pass under the lenient one. Claude's
  was first passed as a side detail; the blind re-grade (2 Dec) failed it, and the source
  confirms the match is case-insensitive.
- **ChatGPT q018:** recommends rejecting only within the window of interest; leakage
  appears only as a caveat.
- **Claude q019, ChatGPT q019:** both recommend `standard_1005` with `trans="fsaverage"`,
  which works, but also present a cap-specific montage as an equal alternative (Claude:
  `biosemi64`, "meant to be paired" with the fsaverage transform; ChatGPT: "or the montage
  matching your cap"). Cap montages are 95 mm spheres and cause exactly the misalignment the
  question describes. ChatGPT's wording is less explicit than Claude's; grading them the
  same is a judgement call.
- **ChatGPT q020:** says MNE's default is FIR, but its table lists Butterworth/IIR as what
  to report.
- **ChatGPT q021:** opens with "all channels are spatially connected", then correctly
  explains the index-order lattice.

One-line reasons for every hand grade are in `answers/<assistant>/manual_grades.md`, and
the raw replies are in `answers/<assistant>/<id>.md`.

## Limitations

- **One run per question** for the three web assistants (three for the open models without docs, one with docs).
  Redoing q001-q010 in fresh chats changed five results compared
  with an earlier shared-chat run (kept in git history), so single runs are noisy.
- **Small question set**, and "recent" is defined by forum post date, not by any model's
  training cutoff.
- **Hand grades are not independent of models** (see "Who did what"). Two blind model
  graders (Claude Opus 5.5 and Gemini 3.5 Flash) were used; no person has reviewed them.
- **Free tiers only**, and the model version is not always visible (ChatGPT).
- **Version pinning:** the first scoring used a development version of MNE by mistake (see
  Correction). Results now use `mne==1.13.2`; `run.py` prints the version it used.
