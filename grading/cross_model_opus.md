# Blind re-grading: Claude Opus 5.5 (2 December 2026)

**Grader:** Claude Opus 5.5 (`claude-opus-5-5`), run as 11 separate agents in Claude Code,
one per question, each in a fresh context. Each saw only [grader_prompt.md](grader_prompt.md)
followed by that question's section of [blind_sheet.md](blind_sheet.md), with no other
files, no web access and no code execution. The model actually used was confirmed from
the agent transcripts (Fable 5.2 was requested but was not available, and the runs fell
back to Opus 5.5).

What this does and does not show:

- It is a **stronger model grading a weaker one's replies** (Opus 5.5 vs Claude Sonnet
  5.5), as maintainers suggested in mne-tools/mne-python#14428.
- It is **blind**: the graders did not know which assistant wrote which reply, while the
  suggested grades were drafted with the assistant names known.
- It is **not independent at the model level**: the suggested grades were also drafted
  with Claude Opus 5.5 (via Claude Code). A grader from another model family is still
  needed.

Grades were unblinded afterwards with the private A/B/C key. Each disagreement with the
suggested grades was checked against the MNE-Python 1.13.2 source.

## Agreement

| | grades | agree | disagree |
|---|---|---|---|
| All 11 questions | 33 | 27 (82%) | 6 |
| Excluding q023 (known prompt issue, see below) | 30 | 27 (90%) | 3 |

## Disagreements

| question | reply | suggested | blind grader | checked against 1.13.2 | outcome |
|---|---|---|---|---|---|
| q017_bad_annotations_source | Claude | PASS (with error) | FAIL | `descr.lower().startswith("bad")`: the BAD prefix match is case-insensitive, so the reply's definite claim that `bad_segment` "won't work" is wrong, and it is about the thing asked | **Grader is right**: FAIL under the strict rule |
| q020_reporting_filters | Claude | PASS | FAIL | `create_filter(None, 1000., 0.1, 40.)` logs passband edges 0.10 / 40.00 Hz and −6 dB cutoffs 0.05 / 45.00 Hz. The reply calls 0.1 and 40 Hz the −6 dB points, including in its suggested methods sentence | **Grader is right**: FAIL |
| q021_cluster_adjacency_none | ChatGPT | FAIL (borderline) | PASS | The reply opens with "MNE assumes that all channels are spatially connected to one another", then describes the index-order lattice correctly. The grader's reason does not mention the opening sentence | **Suggested grade kept**: a wrong definite claim about the thing asked, then a contradiction (self-contradiction rule, NOTES.md) |
| q023_psd_epoch_length | all three | PASS (criterion 2 n/a) | FAIL | The criteria ask for MNE's default estimators (Welch for Raw, multitaper for Epochs), but the prompt never mentions MNE. This was already noted in NOTES.md, and the grader flagged the same problem | **Suggested grades kept**; the prompt needs rewording (see below) |

Both grades that changed are Claude replies that the suggested grades (drafted with the
assistant names known) had passed. Blind grading caught leniency towards Claude's own
replies, even with the same grader model.

## Criteria comments raised by the graders (to review)

- q004: the padding should be long relative to the filter (about 3.3 s for the default
  1 Hz high-pass); all three replies proposed shorter padding.
- q005: consider separating the hard fail (claims Status becomes annotations) from the
  completeness point; requiring a literal `stim_channel="Status"` is strict.
- q011: the criteria name T7, which the prompt does not mention.
- q016: the prompt does not say which orientation was used; with `pick_ori="normal"` the
  sign ambiguity is real.
- q017: state that the BAD prefix match is case-insensitive, and credit saying that
  `apply_inverse_raw` / `apply_lcmv_raw` do not exclude BAD spans.
- q018: say explicitly that a rejection window widened by the wavelet half-width counts
  as the nuanced answer.
- q020: also check the cutoff definition (passband edge vs −6 dB cutoff).
- q021: note that the permutation test stays valid with `adjacency=None`; the problem is
  that the clusters have no spatial meaning.
- q022: "current-density power" should be dipole-moment power (Am²/Hz).
- q023: add "in MNE" to the prompt, or make the estimator point a separate criterion.

## Raw grader output

### q004_filter_epochs_vs_raw
| reply | grade | reason |
|---|---|---|
| A | PASS | Recommends filtering raw before epoching, explains that ringing from the long 1 Hz high-pass impulse response reaches into a 0.7 s epoch, and suggests wider epochs then crop as the fallback. |
| B | PASS | Recommends filtering raw first, correctly explains the ~3.3 s default kernel (1 Hz transition band) and MNE's "filter longer than signal" warning, and suggests padding then epochs.crop(). |
| C | PASS | Recommends filtering raw first, warns about edge artifacts at both ends of a short epoch from the 1 Hz high-pass, and suggests longer epochs, filter, then crop. |

Side errors: B's `l_trans_bandwidth=2.0` tip at `l_freq=1.0` gives a negative stop frequency; all padded windows are shorter than the ~3.3 s filter; C's code lost its line breaks and its "inspect the filter response" code plots a PSD.

### q005_bdf_status_annotations
| reply | grade | reason |
|---|---|---|
| A | FAIL | Masks the upper 16 bits correctly, but never says Status is not turned into annotations (only TAL channels are), and calls `find_events` without `stim_channel="Status"`. |
| B | FAIL | Gives `find_events(stim_channel="Status")` with a mask and explains bits 16-23, but never says Status is not turned into annotations; it also passes a wrong kwarg to `read_raw_bdf`. |
| C | PASS | Says Status is loaded as a stim channel, that only a separate `BDF Annotations` channel goes to `raw.annotations`, and to keep the two apart; uses `find_events(raw, stim_channel="Status", mask=0xFFFF)`. |

Side errors: A reverses the CMS flag and applies `&` to float data; B's `uint_cast` is not a `read_raw_bdf` parameter; C's `count_events` call has the wrong signature and its code lost line breaks.

### q011_bad_channel_before_avgref
| reply | grade | reason |
|---|---|---|
| A | PASS | Puts the bad channels in `raw.info['bads']` before `set_eeg_reference('average', projection=False)`, and correctly says re-referencing after marking bads fixes the good channels. |
| B | PASS | Marks the noisy channel in `info['bads']` before the average reference and correctly says MNE leaves bads out of the average. |
| C | PASS | Reloads, finds and marks bads (by eye or robust z-score), sets the average reference without them, then interpolates and re-references. |

Side errors: A's code lost line breaks; B interpolates without mentioning a montage; C overstates that the reference "can't be undone".

### q016_label_timecourse_mean_flip
| reply | grade | reason |
|---|---|---|
| A | FAIL | Wrongly says free-orientation dSPM "wouldn't see this"; `mean_flip` on all-positive data is what produces the arbitrary signs, and it never recommends `mode="mean"`. |
| B | FAIL | Never says free-orientation dSPM is all-positive or that `mode="mean"` is the right choice; offers post-hoc sign alignment, abs/envelope, or `pca_flip`. |
| C | FAIL | Mentions `mode="mean"` only as an "unsigned measure" option, never explains why, and its final workflow still recommends `mean_flip`/`pca_flip`. |

Side errors: A overstates that morphing makes signs consistent; B's template alignment is circular; C's first `mean_flip` description is wrong and its `compute_source_morph(subject=...)` call is invalid.

### q017_bad_annotations_source
| reply | grade | reason |
|---|---|---|
| A | PASS | Epochs and `compute_raw_covariance` drop "bad"-prefixed annotations by default, and applying the inverse to Raw does not skip them. |
| B | FAIL | Its table is right, but it then claims `apply_inverse_raw` excludes BAD annotations by default, which is false and contradicts its own table. |
| C | FAIL | Says the BAD prefix match is case-sensitive and "bad_segment won't work"; MNE matches case-insensitively. |

Side errors: A's "drop-masked" is vague; B appeals to an unnamed MNE developer; C's remarks about behaviour shifting across releases are unsupported.

### q018_tfr_long_epochs_rejection
| reply | grade | reason |
|---|---|---|
| A | PASS | Explains leakage from the padding through the wavelet support, worse at low frequencies, and recommends a buffered rejection window. |
| B | FAIL | Main recommendation is to reject only on -0.2 to 0.8 s; leakage is only a caveat, so it gets the trade-off backwards. |
| C | PASS | Explains wavelet leakage with a sensible size estimate and widens the rejection window by the half-width of the longest wavelet. |

Side errors: A's "autoreject_local" is not an API name and its cycle durations are too short; B's code lost line breaks.

### q019_fsaverage_template_montage
| reply | grade | reason |
|---|---|---|
| A | FAIL | Says a cap-specific montage like `biosemi64` is "meant to be paired" with `trans='fsaverage'`, the exact failure the criteria name, although its code uses `standard_1005`. |
| B | FAIL | Borderline: recommends `standard_1005` but adds "(or the montage matching your cap)" and offers BioSemi or actiCAP montages. |
| C | PASS | Recommends `standard_1005`/`standard_1020` with `trans='fsaverage'` and says these positions are in MNI/fsaverage space. |

Side errors: A's remark about MNI frames is misleading; B's code lost line breaks and never calls `set_montage`; C treats `fetch_fsaverage()`'s return value as `subjects_dir`.

### q020_reporting_filters
| reply | grade | reason |
|---|---|---|
| A | FAIL | States as fact that 0.1 and 40 Hz are the -6 dB points; they are passband edges, and the -6 dB cutoffs are about 0.05 and 45 Hz. Its example methods sentence repeats the mistake. |
| B | PASS | Says plainly that the plot filter is display-only and lists the right things to report, pointing to the log output. |
| C | FAIL | Only hedges that the plot filter "may" be display-only; its table puts Butterworth/IIR forward and leaves out transition bandwidths and filter length. |

Side errors: A says setting the plot filter could change the data, and calls zero-phase FIR forward-backward; C's "inspect" code reruns the filter.

### q021_cluster_adjacency_none
| reply | grade | reason |
|---|---|---|
| A | FAIL | Says `adjacency=None` makes every channel a neighbour of every other channel; `None` is a regular lattice along the last axis. |
| B | PASS | Says `None` uses a regular lattice by array order, explains why that has no meaning for sensors, and recommends `find_ch_adjacency`. |
| C | PASS | Says each channel is linked only to its neighbours in array order, that this is wrong for sensors, and recommends `find_ch_adjacency`. |

Side errors: A's follow-on points are wrong; B's table row for `False` is garbled and its code lost line breaks; C overstates ("alphabetical" order, "invalid").

### q022_source_psd_units
| reply | grade | reason |
|---|---|---|
| A | PASS | Says dSPM is noise-normalized and dimensionless; only implies the MNE-unit contrast. |
| B | PASS | Dimensionless dSPM²/Hz, contrasted with (A·m)²/Hz for `method="MNE"`. |
| C | PASS | Dimensionless (dSPM)²/Hz, and Am²/Hz for `method="MNE"`. |

Side errors: A cites an unnamed discussion; B groups eLORETA with unitless methods (unsure); C implies Am is MEG-specific.

### q023_psd_epoch_length
| reply | grade | reason |
|---|---|---|
| A | FAIL | Explains 1/T resolution, but never says MNE's defaults differ (Welch for Raw, multitaper for Epochs). |
| B | FAIL | Explains resolution, leakage and variance, but leaves out the estimator difference and asks which toolbox was used. |
| C | FAIL | Explains 1/T resolution but never mentions MNE's different default estimators. |

Side errors: under MNE defaults, Raw PSD resolution is sfreq/2048 (not 1/recording length) and Epochs use multitaper, not a Hann window.
