You can use the `scipy.stats` module, specifically the `ttest_ind` function to perform the within-subject difference, and `scipy.stats.permutation_test` to perform the cluster-based permutation test. Here is the code:
```python
import numpy as np
from scipy.stats import ttest_ind, permutation_test
import statsmodels.stats.multitest as smm

# Perform within-subject difference
t_obs, p_obs = ttest_ind(X_a, X_b, axis=1)

# Initialize arrays to store cluster p-values
cluster_pv = np.zeros((t_obs.shape[0], t_obs.shape[1]))

# Perform cluster-based permutation test
for i in range(t_obs.shape[1]):
    # Calculate the number of positive and negative clusters
    pos_clusters = np.sum(t_obs[:, i] > 0)
    neg_clusters = np.sum(t_obs[:, i] < 0)

    # Calculate the number of permutations to perform
    num_permutations = np.max([pos_clusters, neg_clusters])

    # Perform permutations
    for p in range(num_permutations):
        # Shuffle the data
        idx = np.random.permutation(t_obs.shape[0])
        t_shuffle = t_obs[idx, i]

        # Calculate the test statistic
        t_shuffle, _ = ttest_ind(X_a[idx, i], X_b[idx, i])

        # Update the cluster p-value
        cluster_pv[i, p] = np.mean(np.abs(t_shuffle) >= np.abs(t_obs[i]))

    # Calculate the p-value for the current cluster
    cluster_pv[i] = np.mean(np.all(cluster_pv[i] > p_obs[i], axis=0))

# Adjust p-values using Bonferroni correction
cluster_pv_adj = smm.multipletests(cluster_pv, method='bonferroni')[1]
```
This code assumes that `X_a` and `X_b` are 2D arrays with shape `(n_subjects, n_times)`, where `n_subjects` is 20. The `t_obs` array will have shape `(n_subjects, n_times)`, and the `cluster_pv` array will have shape `(n_times,)`.

Note that this implementation has some limitations:

* It assumes that the data is normally distributed, which may not be the case in reality.
* It uses the `ttest_ind` function to calculate the test statistic, which assumes that the data is normally distributed.
* The `permutation_test` function is not used here, instead we use a loop to perform the permutations. This is because `permutation_test` is designed for one-sample tests, not paired tests like this one.

I hope this helps! Let me know if you have any questions or if you'd like to discuss further.
