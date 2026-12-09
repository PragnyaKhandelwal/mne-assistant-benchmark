When you run `mne.stats.spatio_temporal_cluster_1samp_test` on sensor-level data with a shape of `(n_subjects, n_times, n_channels)` and leave `adjacency=None`, the function will perform a spatial-temporal cluster analysis without any predefined adjacency structure. In this scenario, the function will assume that each sensor is independent of all others, and it will treat each sensor as a separate feature.

### Clustering without Adjacency:
- **Independence Assumption**: Each sensor is treated as an independent feature. This means that the function will not consider the spatial or temporal proximity between sensors when forming clusters. Instead, it will focus on the statistical significance of each sensor's time series independently.

- **Cluster Formation**: Clusters will be formed based on the statistical significance (p-value) of each sensor's time series. If a sensor's time series is significantly different from the reference (typically a baseline or control condition), it will be included in a cluster.

### Is this OK?
While this approach can be useful in certain scenarios where you want to identify statistically significant time series across all sensors without considering their spatial or temporal relationships, it may not always be the best choice for your data. Here are some considerations:

1. **Spatio-Temporal Dependencies**: If your sensors are spatially or temporally correlated, ignoring these dependencies can lead to less meaningful cluster formations. For example, if two sensors are close together and have similar signal patterns, they should ideally be considered together in a cluster.

2. **Biological Relevance**: If the data has a known spatial or temporal structure (e.g., related to different brain regions or different stages of an event), assuming independence can lead to spurious or less relevant clusters.

3. **Statistical Power**: By treating each sensor independently, you might be losing the potential to detect more significant clusters that span multiple sensors. Combining spatial or temporal neighbors can sometimes increase the statistical power of your test.

### Recommendations:
- **Consider Adjacency**: If you have a clear understanding of the spatial or temporal structure of your sensors, you should define an adjacency matrix. This will allow the function to consider the relationships between sensors when forming clusters.
  
- **Visualize Data**: Visualize your data to understand if there are obvious spatial or temporal patterns that you should account for.

- **Compare Results**: If you decide to use an adjacency matrix, compare the results with and without it to see if it affects your findings.

Here's an example of how you might define an adjacency matrix:

```python
import numpy as np
import mne
from scipy.sparse import coo_matrix

# Example data shape: (n_subjects, n_times, n_channels)
n_subjects = 10
n_times = 1000
n_channels = 64
data = np.random.randn(n_subjects, n_times, n_channels)

# Example adjacency matrix (spatial adjacency, assuming a grid layout)
adjacency = mne.connectivity.compute_connectivity(
    data, method='correlation', mode='vector', n_jobs=1,
    verbose=False).connectivity_matrix[0]

# Perform the statistical test with adjacency
t_obs, clusters, cluster_p_values, H0 = mne.stats.spatio_temporal_cluster_1samp_test(
    data, n_permutations=1000, adjacency=adjacency, threshold=None, n_jobs=1)
```

By defining an adjacency matrix, you allow the function to consider the spatial relationships between sensors, which can lead to more meaningful and interpretable clusters.
