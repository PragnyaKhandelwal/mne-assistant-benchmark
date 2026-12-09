When you run `mne.stats.spatio_temporal_cluster_1samp_test` with `adjacency=None`, the function will default to using a spatial adjacency matrix derived from the sensor array.

By default, MNE uses the Euclidean distances between sensors to compute the spatial adjacency matrix. This matrix is then used to identify spatial clusters. The function will also use the temporal autocorrelation of the data to identify temporal clusters.

In the case where you have multiple subjects, the function will first compute the spatial clusters for each subject individually, and then compute the temporal clusters across subjects.

So, to answer your question: yes, that's perfectly fine. This is the default behavior of the function, and it should work as expected.

Here's a rough outline of what's happening under the hood:
1. Spatial clusters are computed for each subject individually using the Euclidean distances between sensors.
2. The spatial clusters are then used to compute temporal clusters across subjects, taking into account the temporal autocorrelation of the data.
3. The function returns the cluster results, including the cluster p-values, etc.

So, if you're not specifying an adjacency matrix, MNE will use the default spatial adjacency matrix based on the sensor array. This should be okay for most cases, but if you have a specific spatial structure or spatial weighting scheme that you want to apply, you can pass in a custom adjacency matrix using the `adjacency` argument.
