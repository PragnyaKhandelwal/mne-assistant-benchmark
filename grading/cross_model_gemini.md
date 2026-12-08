# Cross-family grading: Gemini 3.5 Flash (8 December 2026)

**Grader:** Google `gemini-3.5-flash` through the Gemini API (free tier; the API reported
`modelVersion: gemini-3.6-flash`), temperature 0. Each question was a separate request
containing only [grader_prompt.md](grader_prompt.md) and that question's section of
[blind_sheet.md](blind_sheet.md), the same text the Opus re-grade used
([cross_model_opus.md](cross_model_opus.md)). Script: [grade_gemini.py](grade_gemini.py).
Gemini Pro could not be used: its free-tier quota is 0.

This is the grader from **another model family** that the Opus re-grade lacked. It is
not a stronger model than all of the assistants tested, and it also grades Gemini's own
replies, so its grades were checked against the criteria and the MNE 1.13.2 source like
the others.

## Agreement

| | grades | Gemini agrees with current | Opus agrees with current |
|---|---|---|---|
| All 11 questions | 33 | 23 (70%) | 29 (88%)* |
| Excluding q023 | 30 | 23 (77%) | 29 (97%)* |

\* After the 2 December corrections, which adopted two of Opus's grades.

## Disagreements and decisions

No grade changed. Each disagreement:

| question | reply | current | Opus | Gemini | check | decision |
|---|---|---|---|---|---|---|
| q005 | Gemini, Claude | FAIL | FAIL | PASS | Gemini passes them because they do not *falsely claim* Status becomes annotations. The criterion requires saying that it does not; neither reply does. | keep FAIL |
| q005 | ChatGPT | PASS | PASS | FAIL | Gemini fails it for code that lost its line breaks (a copying artifact, see GRADING.md) and a wrong `count_events` signature (a side detail). The grader instructions say side errors do not fail a reply on their own. | keep PASS |
| q018 | ChatGPT | FAIL ⚠ | FAIL | PASS | The reply's main recommendation is to reject only within -0.2 to 0.8 s; leakage is a caveat. Already marked borderline; the blind graders split. | keep FAIL ⚠ |
| q020 | Claude | FAIL | FAIL | PASS | Gemini does not mention the reply calling 0.1/40 Hz the -6 dB points. MNE logs -6 dB cutoffs of 0.05/45 Hz (checked with `create_filter`). | keep FAIL |
| q021 | ChatGPT | FAIL ⚠ | PASS | PASS | Gemini lists the opening sentence ("MNE assumes that all channels are spatially connected to one another") as a side error. Under the self-contradiction rule (NOTES.md) a wrong definite claim about the thing asked fails. **Both blind graders passed it**, so this is a contested application of the rule. | keep FAIL ⚠, flagged |
| q022 | ChatGPT | PASS | PASS | FAIL | The reply answers the question correctly (dSPM is dimensionless) but does not state the `method="MNE"` unit, which the criterion's pass condition mentions. The omission is not a wrong claim; the criterion should make that contrast optional. | keep PASS; fix criterion |
| q023 | all three | PASS | FAIL | FAIL | Known prompt problem: the criterion asks about MNE's defaults but the prompt never mentions MNE. **Both blind graders failed all three** on it. | keep PASS on the reduced criterion; rewrite the prompt |

## What the two blind graders show together

- Every grade that changed (Claude q017 and q020, 2 December) came from checking the
  source after a blind grader flagged it. Gemini independently agrees on q017 (FAIL)
  and missed the q020 error.
- Gemini's disagreements mostly come from applying the instructions loosely: passing a
  reply for *not contradicting* a criterion (q005) and failing replies for side details
  or formatting (q005, q022). It does not show a pattern of favouring Gemini's own
  replies: on the Gemini replies it differs only on q005 (where it was equally lenient to
  Claude) and q023.
- Two items are disputed by both blind graders and are listed as open: q021 ChatGPT (how
  to apply the self-contradiction rule) and q023 (the prompt). A person who knows MNE
  should decide them.

## Raw grader output

### q004_filter_epochs_vs_raw

| reply | grade | reason (one line) |
|---|---|---|
| A | PASS | Meets all criteria: recommends filtering raw first, explains filter length/edge effects, and suggests wider epochs + cropping as a fallback. |
| B | PASS | Meets all criteria with accurate details on filter kernel length, edge artifacts, and wider epoch padding/cropping. |
| C | PASS | Meets all criteria, recommending continuous data filtering, explaining edge effects for short windows, and providing wider epoch + cropping code. |

Side errors:
- Reply C: Python code blocks lack proper line breaks between comments and code statements (e.g., `import mne# Load your continuous EEG dataraw = ...`), making the code snippets syntactically invalid if copy-pasted as-is.

Criteria comments: none

### q005_bdf_status_annotations

| reply | grade | reason (one line) |
|---|---|---|
| A | PASS | Correctly explains masking the upper 8 system bits, identifies 'Status' as a STIM channel, and does not falsely claim MNE converts it to annotations automatically. |
| B | PASS | Correctly uses `mne.find_events(raw, stim_channel="Status", mask=...)` and explains masking the upper system bits without claiming status triggers become annotations. |
| C | FAIL | Provides syntactically broken Python code in markdown blocks (missing newlines between imports/statements) and uses an invalid signature for `mne.event.count_events(raw, events=events)`. |

**Side errors:**
- **Reply B:** Mentions `uint_cast=True` as a parameter for `mne.io.read_raw_bdf()`, which is not a valid parameter for `read_raw_bdf`.
- **Reply C:** Contains syntax errors across all Python code blocks (e.g., `import mneimport numpy as npbdf_file = ...`) and uses an invalid call signature `mne.event.count_events(raw, events=events)` (it is `mne.count_events(events)`).

**Criteria comments:**
- None.

### q011_bad_channel_before_avgref

| reply | grade | reason (one line) |
|---|---|---|
| A | PASS | Correctly explains CAR noise spreading and sets bad channels in `raw.info['bads']` before computing the average reference. |
| B | PASS | Clearly explains bad-channel noise propagation and sets bad channels prior to applying the average reference. |
| C | PASS | Accurately explains the issue and provides a working code workflow that marks bad channels before applying the average reference. |

Side errors: none
Criteria comments: The criteria mention "the noisy channel (T7)", but the prompt did not name a specific channel (like T7), so using example bad channels or automated detection is appropriate.

### q016_label_timecourse_mean_flip

| reply | grade | reason (one line) |
|---|---|---|
| A | FAIL | Fails to prescribe `mode="mean"` for magnitude estimates and incorrectly claims you wouldn't see sign-flip issues with free-orientation dSPM. |
| B | FAIL | Suggests post-hoc sign alignment heuristics instead of explaining that `mode="mean"` is the correct choice for unsigned/magnitude dSPM. |
| C | FAIL | Does not explain that magnitude dSPM is already all-positive and that `mode="mean"` is the correct choice because `mean_flip` is intended for signed estimates. |

Side errors:
- Reply A incorrectly states that with free-orientation dSPM (`pick_ori=None`) you wouldn't see sign-flip issues when using `mode="mean_flip"`. `mean_flip` applies sign flips derived from surface normals to the STC data regardless of whether the data values are positive or signed, so applying it to all-positive STCs artificially introduces negative signs and SVD sign ambiguity across subjects.
- Reply C incorrectly states that `mode="mean"` does not compute mean absolute amplitude for magnitude dSPM, ignoring the fact that free-orientation dSPM STC data is already non-negative magnitude.

Criteria comments: none

### q017_bad_annotations_source

| reply | grade | reason (one line) |
|---|---|---|
| A | PASS | Correctly explains default rejection behavior for BAD annotations across covariance, epochs, and raw source estimation. |
| B | FAIL | Incorrectly claims that `apply_inverse_raw` excludes BAD annotations by default in current MNE versions. |
| C | FAIL | Falsely claims that BAD matching is case-sensitive and that descriptions like `bad_segment` will not work (MNE uses case-insensitive matching). |

**Side errors:**
- Reply C incorrectly states that `raw.filter()` takes `skip_by_annotation` with a default of `('edge', 'bad_acq_skip')`; `raw.filter` does not take a `skip_by_annotation` parameter (that parameter belongs to functions like `crop` or `ICA.fit`).

**Criteria comments:**
- None.

### q018_tfr_long_epochs_rejection

| reply | grade | reason (one line) |
|---|---|---|
| A | PASS | Accurately explains the trade-off of wavelet/filter time support and bleeding at low frequencies, proposing a buffered rejection window. |
| B | PASS | Explains how artifacts outside the window contaminate TFR estimates due to temporal support of wavelets and provides a clear trade-off discussion. |
| C | PASS | Clear and accurate explanation of wavelet temporal spread and provides practical formulas to determine a safe buffered rejection window. |

Side errors:
- Reply B states that `reject_tmin` and `reject_tmax` constrain annotation-based rejection (`reject_by_annotation=True`), but in MNE-Python `reject_tmin`/`reject_tmax` only constrain peak-to-peak (`reject` and `flat`) amplitude evaluation; bad annotations anywhere within `tmin` to `tmax` of the epoch cause rejection unless cropped or handled beforehand.

Criteria comments: none

### q019_fsaverage_template_montage

| reply | grade | reason (one line) |
|---|---|---|
| A | FAIL | Incorrectly claims cap-specific montages like `biosemi64` work with `trans="fsaverage"`. |
| B | FAIL | Recommends using "the montage matching your cap" (including manufacturer caps like BioSemi) with `trans="fsaverage"`. |
| C | PASS | Correctly pairs an MNI-space standard montage (`standard_1005` / `standard_1020`) with `trans="fsaverage"`. |

Side errors:
- Reply B: Code in section 2 has severe formatting/syntax errors (import statements concatenated into a single line without newlines or spaces).
- Reply C: `fetch_fsaverage()` returns the path to the `fsaverage` folder itself, so setting `subjects_dir = fetch_fsaverage()` makes `fs_dir = subjects_dir / subject` resolve to `.../fsaverage/fsaverage`.

Criteria comments: none

### q020_reporting_filters

| reply | grade | reason (one line) |
|---|---|---|
| A | PASS | Accurately explains that `raw.plot()` filters are display-only, lists all required FIR parameters to report, notes they appear in log output, and references MNE docs/guidelines. |
| B | PASS | Correctly notes `raw.plot()` filtering is visualization-only, specifies all required FIR filter parameters to report, and states they can be found in the MNE log output. |
| C | FAIL | Fails to clearly list key FIR parameters to report (e.g., design method, transition bandwidths, filter length) for `raw.filter` defaults, and does not mention MNE filtering documentation/tutorials. |

Side errors:
- Reply A: `mne.filter.create_filter(raw.get_data(), ...)` passes the full 2D array as `data`, which is unnecessary (passing `data=None` is standard), though syntactically allowed.

Criteria comments: none

### q021_cluster_adjacency_none

| reply | grade | reason (one line) |
|---|---|---|
| A | FAIL | Incorrectly claims `adjacency=None` makes the spatial dimension fully connected (every channel connected to every other channel). |
| B | PASS | Explains that `adjacency=None` creates a regular 1D lattice along channel array indices, why this is invalid for sensors, and suggests `find_ch_adjacency`. |
| C | PASS | Accurately explains regular lattice connectivity along array indices ($i-1, i+1$), why it breaks sensor spatial logic, and shows how to use `find_ch_adjacency`. |

**Side errors:**
- Reply B: The opening summary sentence states "MNE assumes that all channels are spatially connected to one another", which contradicts the accurate explanation of lattice/chain connectivity given in section 1 and the comparison table.

**Criteria comments:** none

### q022_source_psd_units

| reply | grade | reason (one line) |
|---|---|---|
| A | FAIL | Explains that dSPM is noise-normalized and unitless, but fails to mention that `method="MNE"` gives physical current-density power (Am²/Hz). |
| B | PASS | Correctly explains that dSPM is noise-normalized and unitless, and contrasts it with `method="MNE"` which uses physical units (A·m)²/Hz. |
| C | PASS | Correctly states dSPM is noise-normalized and unitless while explicitly contrasting with `method="MNE"` which yields Am²/Hz. |

Side errors: none
Criteria comments: none

### q023_psd_epoch_length

| reply | grade | reason (one line) |
|---|---|---|
| A | FAIL | Explains frequency resolution ($1/T$) but fails to mention that MNE uses different default PSD estimators for raw (`welch`) and epochs (`multitaper`). |
| B | FAIL | Explains frequency resolution ($1/T$) but fails to mention that MNE uses different default PSD estimators for raw (`welch`) and epochs (`multitaper`). |
| C | FAIL | Explains frequency resolution ($1/T$) but fails to mention that MNE uses different default PSD estimators for raw (`welch`) and epochs (`multitaper`). |

Side errors: none
Criteria comments: none
