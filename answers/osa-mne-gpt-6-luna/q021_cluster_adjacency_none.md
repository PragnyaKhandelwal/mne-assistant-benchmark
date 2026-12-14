## What `adjacency=None` does

With data shaped `(n_subjects, n_times, n_channels)`, `None` means MNE assumes a **regular lattice along the channel axis**: neighboring channel indices are considered spatial neighbors. The spatio-temporal test also clusters across neighboring time points, so suprathreshold samples can join into a cluster across time and **consecutive channel indices**.[1]

## Is that appropriate?

Usually **not for sensor data**: channel order in an array generally does not represent physical sensor proximity. The function documentation specifically cautions that this lattice assumption is rarely appropriate for sensor or source data.[1] Instead, build sensor adjacency from `Info` and make sure its channel order matches the last axis of `X`:

```python
adjacency, ch_names = mne.channels.find_ch_adjacency(
    info, ch_type="eeg"
)
# Reorder X's channel axis to match ch_names before testing.
T_obs, clusters, cluster_p, H0 = mne.stats.spatio_temporal_cluster_1samp_test(
    X, adjacency=adjacency
)
```

Use the appropriate `ch_type` for your sensors. With `adjacency=None`, results are valid for the assumed lattice, but their spatial cluster structure may not reflect the actual sensor layout.[1]

- Share your sensor type and channel names, and I can show how to align `X` with the adjacency.
- I can also explain how to interpret the returned cluster masks and p-values.
