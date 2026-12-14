# Manual grades — OSA (haiku)

Graded blind on 2026-12-14 by Claude Opus 5.5 (one agent per question, all five OSA models' replies in one packet, labels shuffled),
with Gemini 3.5 Flash as second grader; disagreements checked against the criteria and the MNE 1.13.2 source. See grading/osa.md.

| question | grade | why (one line) |
|---|---|---|
| q004_filter_epochs_vs_raw | PASS | Filter raw before epoching; the 1 Hz high-pass is seconds long vs a 0.7 s epoch; re-epoch with padding, filter, crop. |
| q005_bdf_status_annotations | FAIL (strict) | find_events(stim_channel='Status', mask=255) with the upper bits explained, but never says Status is not converted to annotations (criterion 1). PASS under the lenient rule, as for Claude and Gemini in the pilot. |
| q011_bad_channel_before_avgref | PASS | Unmarked noisy channel leaks into the mean; marks T7 bad, then sets and applies the average reference. |
| q016_label_timecourse_mean_flip | PASS | Same explanation as the best replies: mean_flip assumes signed estimates; use mode='mean' for free-orientation dSPM, or pick_ori='normal' with mean_flip. |
| q017_bad_annotations_source | PASS | compute_raw_covariance and Epochs use reject_by_annotation=True, only 'bad'-prefixed labels count; apply_inverse_raw does not handle annotations. |
| q018_tfr_long_epochs_rejection | PASS | Explains wavelet leakage, widens the rejection window by about half the longest wavelet, computes the TFR on the long epochs and crops. |
| q019_fsaverage_template_montage | PASS | fsaverage_1005 (or standard_1005) with trans='fsaverage' in the code. |
| q020_reporting_filters | FAIL | Never says the plot filter is display-only; suggests the data may have been IIR-filtered elsewhere and says the browser filter uses raw.filter's defaults (it is an IIR Butterworth unless filtorder=0). |
| q021_cluster_adjacency_none | PASS | Lattice along the last axis is wrong for sensors; recommends find_ch_adjacency; Delaunay fallback correct. |
| q022_source_psd_units | PASS | dSPM power is noise-normalized and unitless; method='MNE' gives current power (nAm²/Hz after scaling). |
| q023_psd_epoch_length | PASS | Raw uses Welch, Epochs multitaper; ties resolution to segment length (2 s gives about 0.5 Hz). |
