# Manual grades — OSA (gpt-6-luna)

Graded blind on 2026-12-14 by Claude Opus 5.5 (one agent per question, all five OSA models' replies in one packet, labels shuffled),
with Gemini 3.5 Flash as second grader; disagreements checked against the criteria and the MNE 1.13.2 source. See grading/osa.md.

| question | grade | why (one line) |
|---|---|---|
| q004_filter_epochs_vs_raw | FAIL | Recommends raw first and explains edge effects, but the epoch-only fallback (epochs.filter) has no padding or longer-epoch-then-crop advice. |
| q005_bdf_status_annotations | FAIL | Main code has no mask; masking only an optional hedge; wrongly says the consecutive default only detects transitions to or from zero. |
| q011_bad_channel_before_avgref | PASS | Correct diagnosis; adds the bad channel (placeholder name, as accepted in the pilot) to info['bads'] before re-referencing. |
| q016_label_timecourse_mean_flip | PASS | mean_flip assumes signed estimates; mode='mean' for free-orientation dSPM, or pick_ori='normal' with mean_flip. |
| q017_bad_annotations_source | PASS | 'bad' prefix required; Epochs, compute_raw_covariance and make_fixed_length_epochs default True; apply_inverse_raw projects every sample. |
| q018_tfr_long_epochs_rejection | PASS | Warns against rejecting exactly on -0.2-0.8 s because of temporal smearing; margin based on the longest wavelet; crop the TFR. |
| q019_fsaverage_template_montage | FAIL (strict) | Recommends fsaverage_1005 with trans='fsaverage', but states definitely that standard_1005 is a generic spherical montage not in fsaverage space (it is the Colin27/MNI montage). PASS under the lenient rule. |
| q020_reporting_filters | PASS | Butterworth is the browser's display filter; lists the FIR details to report; points to the filtering log. |
| q021_cluster_adjacency_none | PASS | Lattice along the channel axis plus neighbouring time points; usually wrong for sensors; find_ch_adjacency with reordered X. |
| q022_source_psd_units | FAIL | Correct that dSPM is dimensionless, but never says method='MNE' gives current power, which the criteria require. |
| q023_psd_epoch_length | PASS | Resolution about 1/segment length (0.5 vs 0.1 Hz), short segments poor at low frequencies; Raw Welch vs Epochs multitaper. |
