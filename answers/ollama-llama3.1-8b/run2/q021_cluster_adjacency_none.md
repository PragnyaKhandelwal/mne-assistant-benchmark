When you run `mne.stats.spatio_temporal_cluster_1samp_test` with `adjacency=None`, the function will treat each sensor as an independent observation, and will form clusters only in the time dimension.

In this case, the clustering is done based on the time series of each sensor, treating each sensor as a separate "channel" in the clustering process. The cluster-forming algorithm will identify contiguous segments of time points that show significant differences from the null distribution, across all sensors.

This is a valid approach, but it's worth noting that it's not the typical way to use this function, which is usually used to identify clusters of spatially contiguous sensors that show significant differences from the null distribution, across multiple time points.

So, if your data has a shape of `(n_subjects, n_times, n_channels)`, and you're interested in identifying spatially contiguous clusters, you should provide an adjacency matrix (or a connectivity matrix) that describes the spatial relationships between sensors. If you're interested in identifying temporal clusters across all sensors, then leaving `adjacency=None` is a valid approach.

However, if you're interested in identifying both spatially and temporally contiguous clusters, you should provide a matrix that describes the spatial relationships between sensors, and also specify a clustering method that can handle both spatial and temporal dimensions.

Here's a code snippet to illustrate the difference:
```python
import numpy as np
import matplotlib.pyplot as plt
from mne import io
from mne.stats import spatio_temporal_cluster_1samp_test

# Example data (n_subjects, n_times, n_channels)
data = np.random.rand(10, 100, 20)  # 10 subjects, 100 time points, 20 channels

# Leave adjacency=None to form clusters only in time dimension
tvals, clusters, p_values, h0 = spatio_temporal_cluster_1samp_test(data, n_jobs=1, adjacency=None)

# Plot the results
plt.plot(tvals)
plt.xlabel('Time')
plt.ylabel('Cluster value')
plt.show()
```
In this example, we're forming clusters only in the time dimension, and plotting the resulting cluster values.

If you want to form clusters that are both spatially and temporally contiguous, you'll need to provide an adjacency matrix that describes the spatial relationships between sensors. For example:
```python
adjacency = np.eye(20)  # connectivity matrix where each sensor is connected to itself
tvals, clusters, p_values, h0 = spatio_temporal_cluster_1samp_test(data, n_jobs=1, adjacency=adjacency)
```
This will form clusters that are both spatially and temporally contiguous.
