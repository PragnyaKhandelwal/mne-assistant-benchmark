# Manual grades — OSA (sonnet)

Graded blind on 2026-12-14 by Claude Opus 5.5 (one agent per question, all five OSA models' replies in one packet, labels shuffled),
with Gemini 3.5 Flash as second grader; disagreements checked against the criteria and the MNE 1.13.2 source. See grading/osa.md.

| question | grade | why (one line) |
|---|---|---|
| q004_filter_epochs_vs_raw | PASS | Filter raw first; filter longer than the epoch and MNE warns; re-epoch longer (-1 to 1.5 s), filter, crop. |
| q005_bdf_status_annotations | FAIL (strict) | find_events(stim_channel='Status', mask=255) and names the CMS/battery bits, but never says Status is not converted to annotations (criterion 1). PASS under the lenient rule, as for Claude and Gemini in the pilot. |
| q011_bad_channel_before_avgref | PASS | Correct diagnosis; marks Fp1 and T7 bad before set_eeg_reference('average', projection=False). |
| q016_label_timecourse_mean_flip | PASS | Free/loose dSPM with pick_ori=None is non-negative, mean_flip is for signed estimates, use mode='mean'; pick_ori='normal' with mean_flip for signed data. |
| q017_bad_annotations_source | PASS | 'bad' prefix, case-insensitive, other labels kept; Epochs and compute_raw_covariance default True; warns apply_inverse_raw has no reject_by_annotation; shows get_data(reject_by_annotation='omit'). |
| q018_tfr_long_epochs_rejection | PASS | Artifacts in the padding leak into the window through the wavelet support; compute the TFR on long epochs and crop. |
| q019_fsaverage_template_montage | PASS | standard_1005 with trans='fsaverage' and subject='fsaverage'; warns BioSemi layouts are not guaranteed to match. |
| q020_reporting_filters | PASS | raw.plot filter is display-only; report the raw.filter parameters (zero-phase FIR, firwin, Hamming, transition bands, -6 dB cutoffs) from the log. |
| q021_cluster_adjacency_none | PASS | None gives a lattice along the channel axis, not meaningful for sensors; recommends find_ch_adjacency with matching channel order. |
| q022_source_psd_units | PASS | dSPM PSD is unitless because noise-normalized; method='MNE' gives current power. |
| q023_psd_epoch_length | PASS | Raw Welch vs Epochs multitaper; resolution about 1/segment length (0.5 Hz vs 0.1 Hz). |
