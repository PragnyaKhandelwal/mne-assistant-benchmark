## What happens with `adjacency=None`

If `adjacency=None`, a regular lattice adjacency is assumed, connecting each spatial location to its neighbor(s) along the last dimension of `X`.[1] Your data has channels last, so channel *i* counts as adjacent to channels *i−1* and *i+1* in array order. Time points are adjacent to their neighbors in time.

## Is that OK?

No, not for sensor data. The docstring says this is rarely appropriate for sensor or source space data, because the order of channels or vertices in the array does not reflect which ones are spatial neighbors.[1]

Two channels that sit next to each other in your montage's channel list may be far apart on the scalp. Two channels that are physically close may be far apart in the list. Clusters will then be merged or split by an arbitrary ordering, and the cluster-level p-values won't mean what you expect.

There is also `adjacency=False`. That assumes no adjacency, so each location is treated as independent and unconnected.[1] You would only want it if you deliberately don't want clustering across channels.

## Recommended fix

Build the adjacency from the sensor layout. For sensor space data, see `mne.channels.find_ch_adjacency`.[1]

```python
adjacency, ch_names = mne.channels.find_ch_adjacency(epochs.info, ch_type="eeg")
# X shape: (n_subjects, n_times, n_channels), channel order must match ch_names
T_obs, clusters, pvals, H0 = mne.stats.spatio_temporal_cluster_1samp_test(
    X, adjacency=adjacency, n_permutations=1000, tail=0
)
```

Make sure the channel order in `X` matches `ch_names`. A related forum thread, [Channel adjacency for EEG data](https://mne.discourse.group/t/channel-adjacency-for-eeg-data/11672), covers differences in results with and without adjacency on EEG.

## Next steps
- Do you want help building a custom adjacency, for example for a montage that has no built-in template?
- Do you want to see how `threshold` or TFCE interacts with adjacency?
- Do you want help checking that your channel order matches the adjacency matrix?
