When you run `mne.stats.spatio_temporal_cluster_1samp_test` on sensor-level data with a shape of `(n_subjects, n_times, n_channels)` and leave the `adjacency=None`, the clusters are formed based on a default adjacency matrix that considers the spatial proximity between sensors on the scalp. The default adjacency matrix is based on the sensor positions and is computed using the `mne.connectivity.compute_adjacency` function with the `'euclidean'` method, which considers sensors that are within a certain Euclidean distance as being neighbors.

Here’s a brief overview of how clusters are formed and what this means:

1. **Default Adjacency Matrix**:
   - When `adjacency=None`, the function computes the adjacency matrix based on the sensor positions. This adjacency matrix is essentially a graph where each sensor is a node, and edges between nodes (sensors) exist if they are within a certain spatial distance.
   - The default distance threshold is typically around 0.07 meters (7 cm), but this can be adjusted using the `ch_info['spatial_layout']` attribute of your `Raw` or `Epochs` object.

2. **Clustering**:
   - The function then uses this adjacency matrix to form clusters of sensors that are spatially connected. A cluster is defined as a set of sensors that are all connected to each other through the adjacency matrix.
   - The `spatio_temporal_cluster_1samp_test` function uses a permutation test to determine if the clusters found are statistically significant compared to a null hypothesis (e.g., no effect).

3. **Spatio-Temporal Clustering**:
   - Since your data has a shape of `(n_subjects, n_times, n_channels)`, the function will perform spatio-temporal clustering. This means that clusters can span across different times and different sensors, as long as they are spatially connected within the adjacency matrix.
   - The temporal dimension allows the clusters to evolve over time, which can be useful for identifying time-varying patterns in your data.

4. **Is This OK?**:
   - Using the default adjacency matrix based on sensor positions is generally acceptable for most sensor-level data, especially when you are interested in spatially connected patterns across sensors.
   - However, if your data has a very irregular layout or if you have specific reasons to consider only certain sensors as neighbors (e.g., only considering sensors in a specific region), you might want to define your own adjacency matrix using the `mne.connectivity.compute_adjacency` function with a different method or threshold.
   - It's always a good practice to inspect the adjacency matrix and the resulting clusters to ensure that they make sense for your specific dataset and research question.

In summary, using the default adjacency matrix based on sensor positions is a reasonable choice for most sensor-level data, and it should generally work well for identifying spatially connected patterns. However, if you have specific requirements or if your data layout is unusual, you might want to consider defining your own adjacency matrix.
