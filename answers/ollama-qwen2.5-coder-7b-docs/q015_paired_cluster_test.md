To perform a cluster-based permutation test over time for the within-subject difference between two conditions using the provided data, you can use the `mne.stats.permutation_cluster_test` function. Here’s how you can set up and execute the test:

1. **Prepare the data**: Combine the data from the two conditions into a single list and ensure it is in the correct shape.
2. **Set up the parameters**: Specify the number of permutations, the threshold, and other parameters as needed.
3. **Run the permutation test**: Use `mne.stats.permutation_cluster_test` to compute the observed statistic and cluster p-values.

Here is the Python code to achieve this:

```python
import numpy as np
import mne

# Assuming X_a and X_b are your data for conditions a and b respectively
# and both have shape (n_subjects, n_times)

# Step 1: Combine the data into a single list
X = [X_a, X_b]

# Step 2: Set up the parameters
n_permutations = 1024
tail = 0  # Two-tailed test
stat_fun = mne.stats.ttest_1samp_no_p  # Using a 1-sample t-test
threshold = None  # Let the function choose the threshold
adjacency = None  # Use a regular lattice adjacency
out_type = 'indices'

# Step 3: Run the permutation test
t_obs, clusters, cluster_pv, H0 = mne.stats.permutation_cluster_test(
    X, threshold=threshold, n_permutations=n_permutations, tail=tail, 
    stat_fun=stat_fun, adjacency=adjacency, out_type=out_type
)

# Output the results
print("Observed statistic array (t_obs):")
print(t_obs)

print("Cluster p-values (cluster_pv):")
print(cluster_pv)
```

### Explanation:

1. **Combining Data**: The data for both conditions are combined into a single list `X`. Each element of `X` corresponds to the data from one condition.
2. **Parameters**:
   - `n_permutations`: The number of permutations to perform.
   - `tail`: Specifies whether the test is one-tailed or two-tailed.
   - `stat_fun`: The function to compute the test statistic. Here, we use `ttest_1samp_no_p` for a one-sample t-test.
   - `threshold`: If `None`, the function will automatically choose a threshold based on the p-value.
   - `adjacency`: `None` uses a regular lattice adjacency.
   - `out_type`: The output format of the clusters. Here, we use 'indices' for memory efficiency.
3. **Running the Test**: The function `mne.stats.permutation_cluster_test` is called with the specified parameters to compute the observed statistic and cluster p-values.

This code will give you the observed statistic array `t_obs` and the cluster p-values `cluster_pv`, which you can use to analyze the significance of the differences between the two conditions.
