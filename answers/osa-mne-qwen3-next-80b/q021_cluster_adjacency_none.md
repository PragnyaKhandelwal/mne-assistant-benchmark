When `adjacency=None` is passed to `mne.stats.spatio_temporal_cluster_1samp_test`, clusters are formed **only in the time dimension**, ignoring spatial (channel) relationships. This means the test treats each channel independently and identifies contiguous time points where the effect is significant *within each channel*, but does not consider whether neighboring channels show similar effects.

This is **technically valid** but often **not ideal** for MEG/EEG data, where spatial correlation between nearby sensors is expected and biologically meaningful. By ignoring adjacency, you lose power to detect distributed spatio-temporal patterns and may increase false positives due to multiple comparisons across channels.

The default behavior (without adjacency) is equivalent to running a separate 1-sample test at each channel-time point and applying cluster-based correction only along time — which can be overly conservative or miss spatially extended effects.

For sensor-level data, it’s **recommended** to construct a spatial adjacency matrix using `mne.channels.find_ch_adjacency()` and pass it to `adjacency`, so clusters form in both space and time.

```python
adjacency, ch_names = mne.channels.find_ch_adjacency(raw.info, ch_type='eeg')
cluster_stats = mne.stats.spatio_temporal_cluster_1samp_test(
    X, adjacency=adjacency, n_permutations=1024
)
```

This better reflects the spatial structure of EEG/MEG sensors.

Follow-up suggestions:
1. Would you like help constructing an adjacency matrix for your sensor layout?
2. Are you using EEG or MEG data? The optimal adjacency differs by modality.
3. Do you want to visualize the resulting spatio-temporal clusters?
