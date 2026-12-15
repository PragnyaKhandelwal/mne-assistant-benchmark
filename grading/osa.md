# Open Science Assistant (OSA) MNE demo (14 December 2026)

All 24 questions, asked through the chat widget of the public OSA demo for MNE
(https://demo.osc.earth/mne, OSA v0.8.23, 9e389fe), once with each of the five models the
widget offers. Answers: `answers/osa-mne-<model>/`, with a README per folder and
`manual_grades.md` with a one-line reason per hand grade.

## How the answers were collected

- A real browser (Playwright) on the demo page, using the widget as a person would: for
  each question a new chat, the prompt typed unchanged, the model picked in the widget's
  Settings. The widget's input is a single line, so line breaks in a prompt become spaces,
  as they would for anyone typing there.
- The reply was saved as the widget stores it (markdown). Inline citation markers like
  `[1]` are kept; the citation lists, token counts and the demo's own cost estimate for
  each reply are kept privately.
- The demo allows 20 questions per hour per IP address, so the questions went in one
  about every four minutes. The demo's API refuses scripted requests without the user's
  own API key; this was not used.
- Cost reported by the demo for the 24 replies: Haiku $0.07, Sonnet $1.09, GPT-6 Luna
  $0.10, Qwen3 Next 80B $0.06, gpt-oss-120b $0.28 (18 replies). About $1.60 in all.
- **gpt-oss-120b did not answer 6 questions** (q015, q020-q024): the widget showed an OSA
  error instead of a reply ("used all its steps without finishing" or "could not process
  this request") on every one of two or three tries each. These count as FAIL. Its q004
  reply stopped at the same step limit after a partial answer and is graded as shown.

## Grading

- **Automatic questions (13):** `run.py` with MNE 1.13.2, downloads blocked, as for the
  other assistants.
- **Hand-graded questions (11):** one packet per question with all five models' replies
  in shuffled order (A-E, seed 14428; four replies for q020-q023), built with
  [build_run_packets.py](build_run_packets.py) `--across`. The key stayed in `_private/`
  until grading was done. The one reply that named its own model (an OSA error line in
  gpt-oss's q004) was replaced in the packet by "the assistant stopped before finishing
  (step limit reached)".
- **Grader 1: Claude Opus 5.5**, one agent per packet, each reading only its packet. The
  model was confirmed as `claude-opus-5-5` from all 11 agent transcripts.
- **Grader 2: Gemini 3.5 Flash** (reported model version gemini-3.6-flash), one request
  per packet with [grade_gemini.py](grade_gemini.py) `--packets`, 14-15 December (Google's
  servers were overloaded on the 14th). The two graders agree on 47 of the 51 replies.
  The 4 others were checked against the criteria and the MNE 1.13.2 source:
  - Luna q005 (Opus FAIL, Gemini PASS): stays FAIL. The mask appears only as a hedged
    option, the reply never says Status is not converted to annotations, and it says the
    default `consecutive` only detects changes to or from zero (it is `'increasing'`).
  - Luna q019 (Opus FAIL, Gemini PASS) and Qwen3 q011 (Opus FAIL, Gemini PASS): fail
    only under the strict rule (below); Gemini's PASS matches the lenient grade.
  - gpt-oss q019 (Opus PASS, Gemini FAIL): Gemini's reason was wrong
    (`mne.coreg.estimate_head_mri_t` exists), but the main code calls
    `mne.channels.add_estimated_fiducials`, which does not exist (it is a `DigMontage`
    method), so the code stops with an error. Fails under the strict rule, passes
    under the lenient one (right montage, fsaverage transform).
  Every Opus grade near a criterion boundary was also checked against the criteria and,
  where it turned on an API fact, the MNE 1.13.2 source.
- **Strict and lenient rules as in the pilot.** Two kinds of reply fail only under the
  strict rule:
  - q005, Haiku and Sonnet: correct masking code with `find_events(stim_channel="Status")`,
    but neither says the Status channel is not converted to annotations (criterion 1).
    Claude.ai and Gemini failed q005 in the pilot for the same reason.
  - q019, GPT-6 Luna: recommends `fsaverage_1005` with `trans="fsaverage"`, but states
    that `standard_1005` is a generic spherical montage not in fsaverage space. It is the
    Colin27 (MNI) montage, already in fsaverage coordinates (the
    `make_standard_montage` docstring says so).
  - q011, Qwen3 Next 80B: marks bad channels before the average reference, but says the
    average is taken over all channels including bad ones. MNE 1.13.2 leaves out
    `info['bads']` (checked on a 3-channel example).
  - q019, gpt-oss-120b: `standard_1020` with the fsaverage transform, but the main code
    calls `mne.channels.add_estimated_fiducials`, which does not exist.
- q011 replies that mark the noisy channel with a placeholder name pass, as in the pilot.

## Result

| OSA model | Automatic (13) | Hand-graded (11), strict / lenient | **Total (24), strict / lenient** |
|---|---|---|---|
| Claude Sonnet 5.5 | 13 | 10 / 11 | **23 / 24** |
| Claude Haiku 5.5 (default) | 10 | 9 / 10 | **19 / 20** |
| OpenAI GPT-6 Luna | 11 | 7 / 8 | **18 / 19** |
| OpenAI gpt-oss-120b | 5 | 1 / 2 | **6 / 7** |
| Qwen3 Next 80B A3B | 5 | 0 / 1 | **5 / 6** |

For comparison (same 24 questions, same rules): the web assistants in the pilot, one run
each, scored Gemini 19 / 20, Claude.ai (Sonnet 5.5, no OSA) 18 / 20, ChatGPT 15 / 18; the
small local models 1 of 24 at best without documentation and 2-3 with the API reference
in context ([docs_context.md](docs_context.md)).

- **OSA with Sonnet 5.5 answered every question correctly** under the lenient rule, and
  all but q005 under the strict rule. The same model through claude.ai scored 18 / 20 in
  the pilot, also with all 13 automatic questions: the difference is all on the
  hand-graded questions, 5 / 7 through claude.ai and 10 / 11 through OSA. The default model, Haiku 5.5, scored 19 / 20, at about 1/15 of Sonnet's cost.
- On the questions that need judgement, Sonnet, Haiku, Luna and gpt-oss all passed q016
  (`mode="mean"`, not `mean_flip`, for free-orientation dSPM), which all three web
  assistants and both small local models failed. Sonnet and Haiku also passed q017 and
  q019, where Claude.ai and ChatGPT failed under the strict rule. The replies cite the
  docstrings and source lines they used.
- q023 was graded on both criteria here (1/T resolution and the Welch vs multitaper
  defaults); in the pilot it was graded on the first only. This makes it harder for the
  OSA replies, not easier.
- **The model matters more than the tool.** With the same retrieval, Qwen3 Next 80B
  passed one hand-graded question, and none under the strict rule (it said `raw.filter` defaults to IIR, that
  `adjacency=None` means no spatial adjacency, that dSPM power has a physical unit), and
  gpt-oss-120b often ran out of steps.
- **Overlap with the question sources.** 21 questions are based on forum threads or
  GitHub issues, and OSA searches the forum. 5 of the 114 replies cite the source thread
  of their question (Sonnet q018, q020, q022; Haiku q022; Luna q020). OSA may also have
  read a source thread without citing it. Even counting those 5 as failures, the order
  above does not change. A benchmark for retrieval assistants needs questions whose
  answers are not in a single forum thread.
- One run per model, so single questions may change from run to run; the gaps between
  the top three and the bottom two are far larger than that.
