When you run `mne.stats.spatio_temporal_cluster_1samp_test` on sensor-level data with a shape of `(n_subjects, n_times, n_channels)` and leave `adjacency=None`, clusters are formed based on spatial adjacency between sensors (i.e., spatial vertices). 

Here’s how it works:

1. **Default Adjacency**: If `adjacency=None`, a regular lattice adjacency is assumed, connecting each spatial location to its neighbor(s) along the last dimension of `X`, which in this case is the `n_channels` dimension.

2. **Clustering Algorithm**: The function uses the permutation cluster test algorithm, which considers the spatial adjacency between sensors to form clusters. The clusters are essentially groups of sensors that show significant statistical activity (e.g., t-values) relative to the baseline or another condition.

3. **Cluster Formation**: The clusters are formed by identifying contiguous groups of sensors where the statistical values (e.g., t-values) exceed the threshold. The threshold can be specified directly or automatically chosen based on the number of observations and the desired p-value.

4. **Output**: The function returns the observed t-statistic (`t_obs`), the list of clusters (`clusters`), the p-values for each cluster (`cluster_pv`), and the maximum cluster-level statistics observed under permutation (`H0`).

This approach is generally acceptable for sensor-level data because it takes into account the spatial correlations between sensors. However, it assumes that the sensors are arranged in a regular grid (e.g., an MEG helmet), which may not be the case for all types of sensor arrays (e.g., EEG arrays with irregular electrode placements).

If your sensor array has a non-standard layout, it might be more appropriate to manually define the adjacency matrix using `mne.channels.find_ch_adjacency` with the appropriate channel type (e.g., `'eeg'`, `'mag'`, `'grad'`). This would ensure that the clustering respects the actual spatial relationships between sensors.

In summary, setting `adjacency=None` with sensor-level data is a straightforward approach, but you should ensure that it aligns with your specific experimental setup and assumptions about sensor adjacency.
