To perform a cluster-based permutation test for the within-subject difference between two conditions (`X_a` and `X_b`), you can follow these steps:

1. Compute the within-subject difference for each participant.
2. Compute the observed test statistic.
3. Permute the labels (conditions) and compute the test statistic for each permutation.
4. Identify clusters of significant differences.
5. Calculate cluster p-values.

Here's a step-by-step Python code to achieve this using the `nilearn` library:

```python
import numpy as np
from nilearn import datasets, plotting
from nilearn.stats import permutation_cluster_1samp_test

# Assuming X_a and X_b are your data arrays of shape (n_subjects, n_times)
n_subjects, n_times = X_a.shape

# Step 1: Compute the within-subject difference
diff = X_a - X_b

# Step 2: Compute the observed test statistic
t_obs, clusters, pvals, _ = permutation_cluster_1samp_test(diff, n_permutations=1000, n_jobs=-1)

# Step 3: Store the observed statistic array and cluster p-values
t_obs = t_obs
cluster_pv = pvals

# Optional: Plot the results
mask = np.abs(t_obs) > 0  # Mask to show significant clusters
plotting.plot_stat_map(t_obs, threshold=0, mask_img=mask, title='Observed t-statistic',
                      colorbar=True, symmetric_cbar=False)

# Optional: Print the cluster p-values
print("Cluster p-values:", cluster_pv)
```

### Explanation:

1. **Compute the within-subject difference**:
   ```python
   diff = X_a - X_b
   ```

2. **Compute the observed test statistic**:
   ```python
   t_obs, clusters, pvals, _ = permutation_cluster_1samp_test(diff, n_permutations=1000, n_jobs=-1)
   ```
   - `permutation_cluster_1samp_test` function from `nilearn.stats` performs a permutation test for a single sample test. It returns the observed t-statistic, cluster indices, p-values for each cluster, and the number of permutations.

3. **Store the observed statistic array and cluster p-values**:
   ```python
   t_obs = t_obs
   cluster_pv = pvals
   ```

4. **Optional: Plot the results**:
   ```python
   mask = np.abs(t_obs) > 0  # Mask to show significant clusters
   plotting.plot_stat_map(t_obs, threshold=0, mask_img=mask, title='Observed t-statistic',
                         colorbar=True, symmetric_cbar=False)
   ```
   - This plots the observed t-statistic, highlighting significant clusters.

5. **Optional: Print the cluster p-values**:
   ```python
   print("Cluster p-values:", cluster_pv)
   ```

### Notes:
- The `n_permutations` parameter controls the number of permutations. A higher number will provide more accurate p-values but will take longer to compute.
- The `n_jobs` parameter specifies the number of parallel jobs to run for the permutations. Setting it to `-1` uses all available cores.

This code should help you perform a cluster-based permutation test for the within-subject difference between two conditions.
