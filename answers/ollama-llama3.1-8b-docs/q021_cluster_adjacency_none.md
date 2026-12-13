According to the documentation, if `adjacency=None`, a regular lattice adjacency is assumed. This means that each spatial location (i.e., each channel) is connected to its neighbor(s) along the last dimension of `X` (i.e., the "channels" dimension).

In your case, since `X` has shape `(n_subjects, n_times, n_channels)`, the last dimension is the "channels" dimension. Therefore, clusters are formed by connecting channels that are spatially adjacent.

This is a common and acceptable way to form clusters in sensor-level data, especially when the spatial adjacency between channels is regular and isotropic. However, keep in mind that this assumes a regular lattice structure, which may not always be the case in real-world data. In such cases, using a more sophisticated adjacency matrix (e.g., one derived from Delaunay triangulation) may be more appropriate.

To confirm, you can check the output of `mne.stats.spatio_temporal_cluster_1samp_test` to see how the clusters are formed and whether they make sense for your specific data and analysis goals.
