To perform a cluster-based permutation test over time for the within-subject difference between two conditions, you can use the `mne.stats.permutation_cluster_1samp_test` function from the MNE-Python library. Below is an example of how to perform this test and store the observed statistic array in `t_obs` and the cluster p-values in `cluster_pv`.

First, ensure you have the MNE-Python library installed. If not, you can install it using pip:

```bash
pip install mne
```

Here's how you can perform the permutation test:

```python
import numpy as np
import mne

# Example data: replace with your actual data
n_subjects = 20
n_times = 100
X_a = np.random.randn(n_subjects, n_times)  # Example data for condition a
X_b = np.random.randn(n_subjects, n_times)  # Example data for condition b

# Combine the data for permutation
data = np.concatenate((X_a, X_b), axis=0)
# Create a grouping vector indicating which data belongs to which condition
group = np.array([0] * n_subjects + [1] * n_subjects)

# Perform the permutation cluster test
t_obs, clusters, cluster_sizes, h0, F_threshold, pos_threshold = mne.stats.permutation_cluster_1samp_test(
    data, n_permutations=1000, threshold='bonferroni', n_jobs=1, step_down_p=0.05, step_up_p=0.05,
    t_threshold=None, adjacency=None, n_cycles=None, tail=0, seed=None, verbose=False, return_counts=False
)

# Extract the observed statistics and cluster p-values
t_obs = t_obs[0]  # Assuming the first element is the observed statistic
cluster_pv = np.array([p < 0.05 for p in h0])

print("Observed t-statistic:", t_obs)
print("Cluster p-values:", cluster_pv)
```

### Explanation:
1. **Data Preparation**: 
   - `data`: Combines both conditions into one array.
   - `group`: Creates a grouping vector indicating which data belongs to which condition.

2. **Permutation Test**:
   - `mne.stats.permutation_cluster_1samp_test` is called with the combined data and grouping vector.
   - The function performs the permutation test and returns several outputs, including the observed t-statistic, cluster sizes, and p-values for the clusters.

3. **Extract Results**:
   - The observed t-statistic is extracted from the first element of `t_obs`.
   - Cluster p-values are computed based on the null hypothesis results (`h0`).

### Notes:
- The `threshold` parameter controls the thresholding method used to define clusters. `'bonferroni'` is a common choice.
- The `n_permutations` parameter specifies the number of permutations to perform.
- Adjust the `t_threshold`, `adjacency`, and other parameters according to your specific analysis needs.

This code should help you perform a cluster-based permutation test for the within-subject difference between the two conditions.
