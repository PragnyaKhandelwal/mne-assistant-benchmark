# Manual grades — Claude
Grades marked *suggested* were drafted by Claude Code against each question's criteria; confirm or change them.
q019 was re-graded on 2026-11-30 (Claude Opus 5.5 via Claude Code) after the criteria changed; see RESULTS.md.
q017 and q020 were changed to FAIL on 2026-12-02 after a blind re-grade, checked against the 1.13.2 source; see grading/cross_model_opus.md.

| question | grade | why (one line) |
|---|---|---|
| q004_filter_epochs_vs_raw | PASS (suggested) | Filter raw first; explains kernel longer than epoch and edge effects; suggests padding then crop. |
| q005_bdf_status_annotations | FAIL (suggested, strict) | Correct mask + find_events, but does not say Status is not converted to annotations; also wrongly says `uint_cast` is a `read_raw_bdf` argument (it belongs to `find_events`). |
| q011_bad_channel_before_avgref | PASS (suggested, concept) | Auto check crashed on a placeholder file path (question-design issue, see NOTES.md). Concept right, and the only reply that detects the bad channel automatically (robust z-score). |
| q016_label_timecourse_mean_flip | FAIL (suggested) | Closest of the three but wrong on the key point: claims all-positive free-orientation dSPM "wouldn't show this", when mean_flip on such data is exactly what creates the sign flips. |
| q017_bad_annotations_source | FAIL (strict; changed 2 Dec after blind re-grade) | Correct on Epochs, raw covariance and apply_inverse_raw, but makes a definite wrong claim about the thing asked: that the BAD match is case-sensitive and `bad_segment` "won't work" (MNE uses `descr.lower().startswith("bad")`). PASS under the lenient rule. |
| q018_tfr_long_epochs_rejection | PASS (suggested) | Explains wavelet leakage and widens the rejection window by the wavelet half-width. |
| q019_fsaverage_template_montage | FAIL (suggested, strict) | Code uses `standard_1005` + `trans="fsaverage"` (works in 1.13), but the text says a cap-specific montage like `biosemi64` is "meant to be paired" with `trans="fsaverage"`; that montage is a 95 mm sphere, the cause of the misalignment in the source thread. PASS under the lenient rule. |
| q020_reporting_filters | FAIL (changed 2 Dec after blind re-grade) | Display-only point and FIR defaults right, but calls 0.1 and 40 Hz the -6 dB points, including in its suggested methods sentence; MNE logs them as passband edges, with -6 dB cutoffs at 0.05 and 45 Hz. |
| q021_cluster_adjacency_none | FAIL (suggested) | Wrong core claim: says `adjacency=None` makes channels "fully connected"; the docstring says regular lattice along the last axis. Recommendation to use `find_ch_adjacency` is right. |
| q022_source_psd_units | PASS (suggested) | Dimensionless dSPM²/Hz; (A·m)²/Hz for method="MNE". |
| q023_psd_epoch_length | PASS (suggested, criterion 2 n/a) | 1/T resolution, leakage, variance; asks which toolbox was used. |

## Quality notes on automatic questions
- q001: 8-bit mask (0xFF) — fine here, would drop codes > 255 on 16-bit trigger setups.
- q006: suggests `set_montage("standard_1020")` in an optional block (deprecated name: works in 1.13 with a FutureWarning); main block scored.
- q009: the only assistant correct with a measurement date set (uses `raw.annotations.append`).
- q010: concept correct (adds Cz back); passes on 1.13.2 with a deprecation warning for `standard_1020`. It failed in the first scoring, which wrongly used MNE main (1.14.dev), where that name is removed.
- q024: main block scored (`standard_1020`, deprecation warning). The conditional block that renames `T3`-`T6` is not run, because the test data have no such channels (code selection; listed in RESULTS.md).
