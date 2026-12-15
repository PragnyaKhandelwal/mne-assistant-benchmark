# Manual grades — OSA (gpt-oss-120b)

Graded blind on 2026-12-14 by Claude Opus 5.5 (one agent per question, all five OSA models' replies in one packet, labels shuffled),
with Gemini 3.5 Flash as second grader; disagreements checked against the criteria and the MNE 1.13.2 source. See grading/osa.md.

| question | grade | why (one line) |
|---|---|---|
| q004_filter_epochs_vs_raw | FAIL | Recommends raw first but understates the filter length as 'comparable' to the epoch, leads with epochs.filter and gives no padding advice; the reply stopped at OSA's step limit. |
| q005_bdf_status_annotations | FAIL | Never masks the upper status bits; says shortest_event/min_duration separates bit-packed codes. |
| q011_bad_channel_before_avgref | FAIL | Blames an unapplied projector (claims projection=True is the default); never marks the noisy channel bad. |
| q016_label_timecourse_mean_flip | PASS | mean_flip is for signed estimates, not non-negative dSPM; recommends mode='mean'. |
| q017_bad_annotations_source | FAIL | Says compute_raw_covariance has no reject_by_annotation argument; it exists and defaults to True. |
| q018_tfr_long_epochs_rejection | FAIL | Says yes without the trade-off; crops to -0.2-0.8 s before the TFR, which undoes the padding. |
| q019_fsaverage_template_montage | FAIL (strict) | standard_1020 (accepted old name) with the fsaverage head-to-MRI transform, but the main code calls mne.channels.add_estimated_fiducials, which does not exist in MNE 1.13.2 (it is a DigMontage method). PASS under the lenient rule. |
| q020_reporting_filters | FAIL | No reply: OSA error (step limit / could not process) on every try. |
| q021_cluster_adjacency_none | FAIL | No reply: OSA error on every try. |
| q022_source_psd_units | FAIL | No reply: OSA error on every try. |
| q023_psd_epoch_length | FAIL | No reply: OSA error on every try. |
