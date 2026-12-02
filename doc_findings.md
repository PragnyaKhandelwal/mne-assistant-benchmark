# Documentation findings

MNE documentation pages that the pilot failures point to, checked against the MNE 1.13.2
sources. These are suggestions for discussion. Maintainers have said small doc PRs are
welcome where they would also help human readers (mne-tools/mne-python#14428).
The status of each documentation PR is noted in the last column.

| Failure | Assistants | Page | What seems unclear or missing | Suggested change |
|---|---|---|---|---|
| `mean_flip` used on all-positive dSPM estimates (q016; forum 11491) | all three | `mne.extract_label_time_course`, `SourceEstimate.extract_label_time_course` (`mode`; shared text in `mne/utils/docs.py`, `eltc_mode_notes`) | The modes are described, but not when *not* to use `mean_flip`. The default `mode="auto"` uses `mean_flip` for every surface estimate that is not a vector estimate, including free-orientation dSPM/sLORETA/eLORETA, which are non-negative magnitudes. | One or two sentences: the sign flip assumes signed estimates (for example `pick_ori="normal"`); for magnitude estimates, use `"mean"`. **Merged:** [#14621](https://github.com/mne-tools/mne-python/pull/14621) (1 Dec 2026). |
| Cap-specific montage paired with `trans="fsaverage"` (q019; forum 11887) | Claude, ChatGPT | Template-MRI tutorial (`tutorials/forward/35_eeg_no_mri.py`) | The tutorial uses `fsaverage_1005`, and the `make_standard_montage` docstring says which montages are in fsaverage coordinates, but nothing warns that cap montages (`biosemi64`, `easycap-M1`, ...) are idealized 95 mm spheres that do not line up with fsaverage. That was the cause in the forum thread. | A one-sentence note next to `fsaverage_1005` in the tutorial. **Merged:** [#14628](https://github.com/mne-tools/mne-python/pull/14628) (2 Dec 2026). |
| `adjacency=None` described as fully connected or harmless (q021; forum 6800) | Claude, ChatGPT | `spatio_temporal_cluster_1samp_test` and related functions (`adjacency`; shared text `adjacency_clust`) | The docstring is accurate (a regular lattice along the last dimension), but it does not say that this is rarely right when that dimension is sensors or source vertices. | Add one sentence pointing to `find_ch_adjacency` / `spatial_src_adjacency` for such data. **Merged:** [#14629](https://github.com/mne-tools/mne-python/pull/14629) (2 Dec 2026). |
| Annotation onsets shifted when the recording has a measurement date (q009, earlier runs; forum 7040) | Gemini, ChatGPT | `mne.Annotations` (`orig_time`), `Raw.set_annotations` | How onsets relate to `first_samp` and `meas_date`, and when `first_samp` must be subtracted, is easy to get wrong. | A short worked example: events to annotations, with and without `meas_date`. |
| Status channel assumed to become annotations (q005) | (criterion not met by Gemini, Claude) | `read_raw_bdf` notes | The notes explain that only TAL channels are parsed; the distinction could be stated earlier. | Possibly move that sentence up; low priority. |
| Original events reused after `raw.resample` (q007) | Gemini, ChatGPT | `Raw.resample` | The docstring already warns against epoching resampled data and offers the `events` parameter. | None: the docs look clear; the models miss them. |

**Withdrawn (30 Nov):** a row about the 1.13 montage rename. The old names still work in
1.13 with a deprecation warning (the first scoring wrongly used a development version; see
RESULTS.md), and maintainers said old names that still work are fine.
