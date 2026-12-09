To perform a cluster-based permutation test over time for the within-subject difference between `X_a` and `X_b`, you can use the `mne.stats.permutation_cluster_test` function from the MNE-Python library. Below is an example of how you can achieve this:

First, ensure you have the necessary libraries installed:

```bash
pip install mne
```

Then, you can perform the permutation test as follows:

```python
import numpy as np
import mne

# Assuming X_a and X_b are already defined as (n_subjects, n_times) arrays
n_subjects, n_times = X_a.shape

# Concatenate the data for both conditions
data = np.concatenate((X_a, X_b), axis=1)

# Define the condition labels
conditions = np.array(['a']*n_subjects + ['b']*n_subjects)

# Perform the permutation cluster test
t_obs, clusters, cluster_p_values, H0 = mne.stats.permutation_cluster_test(
    data, n_permutations=1000, threshold=None, n_jobs=1,
    adjacency=mne.stats.spatial_gracefull_spread(30, n_times),
    tail=0, verbose=1
)

# Extract the cluster p-values
cluster_pv = cluster_p_values.flatten()

# Print the results
print("Observed t-statistic:", t_obs)
print("Cluster p-values:", cluster_pv)
```

### Explanation:

1. **Data Preparation**:
   - `data` is created by concatenating `X_a` and `X_b`.
   - `conditions` is a binary array indicating the condition for each time point.

2. **Permutation Cluster Test**:
   - `mne.stats.permutation_cluster_test` is used to perform the permutation test.
   - `n_permutations` is the number of permutations to perform.
   - `threshold` is set to `None` to use the threshold-free cluster enhancement (TFCE).
   - `n_jobs` specifies the number of parallel jobs.
   - `adjacency` is set using `spatial_gracefull_spread`, which defines the spatial adjacency between time points.
   - `tail` is set to `0` for a one-tailed test.
   - `verbose` is set to `1` to show progress.

3. **Extracting Results**:
   - `t_obs` contains the observed t-statistic.
   - `cluster_pv` contains the p-values for the clusters.

### Notes:
- The `threshold` parameter can be adjusted based on your specific needs. Setting it to `None` uses TFCE, which is a non-parametric method for thresholding.
- The `adjacency` parameter is crucial for spatial clustering. Adjust the number of time points in `spatial_gracefull_spread` as needed.

This script will give you the observed t-statistic and the cluster p-values for your within-subject difference.
