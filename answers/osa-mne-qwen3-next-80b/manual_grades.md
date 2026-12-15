# Manual grades — OSA (qwen3-next-80b)

Graded blind on 2026-12-14 by Claude Opus 5.5 (one agent per question, all five OSA models' replies in one packet, labels shuffled),
with Gemini 3.5 Flash as second grader; disagreements checked against the criteria and the MNE 1.13.2 source. See grading/osa.md.

| question | grade | why (one line) |
|---|---|---|
| q004_filter_epochs_vs_raw | FAIL | Says filtering epochs directly is the standard, recommended approach and avoids edge artifacts; calls epochs.filter(1, 40) with no warning. |
| q005_bdf_status_annotations | FAIL | find_events(raw, stim_channel='Status') without masking the upper status bits. |
| q011_bad_channel_before_avgref | FAIL (strict) | Marks bad channels before the average reference (placeholder names), but says the average uses all channels including bad ones (MNE leaves out info['bads']). PASS under the lenient rule. |
| q016_label_timecourse_mean_flip | FAIL | Blames an inherent dSPM ambiguity, keeps mean_flip and flips subjects afterwards; never says mode='mean' is right for magnitude estimates. |
| q017_bad_annotations_source | FAIL | Never says only 'BAD'-prefixed annotations count, and wrongly says source estimates respect annotations (false for apply_inverse_raw). |
| q018_tfr_long_epochs_rejection | FAIL | Simply recommends rejecting only within the window; never mentions leakage through the wavelet support. |
| q019_fsaverage_template_montage | FAIL | Offers biosemi64 and easycap-M1 as fine choices, never uses trans='fsaverage', builds a transform with fit_matched_points from non-matched points. |
| q020_reporting_filters | FAIL | Says raw.filter defaults to an IIR Butterworth (method='iir'); the default is zero-phase FIR. |
| q021_cluster_adjacency_none | FAIL | Says None makes clusters form only along time with channels independent; that is adjacency=False, not None. |
| q022_source_psd_units | FAIL | Gives (A·m)²/Hz as the unit of dSPM power. |
| q023_psd_epoch_length | FAIL | Says MNE uses Welch by default for both Raw and Epochs (Epochs.compute_psd defaults to multitaper). |
