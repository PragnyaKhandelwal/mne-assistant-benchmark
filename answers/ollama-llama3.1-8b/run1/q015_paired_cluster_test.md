Here's an example code in Python using the `scipy` and `numpy` libraries to perform a cluster-based permutation test:

```python
import numpy as np
from scipy.stats import ttest_rel
import statsmodels.stats.multitest as smm

def cluster_permutation_test(X_a, X_b, n_times, n_subjects, n_permutations=1000):
    # Calculate the within-subject differences
    diff = X_a - X_b
    
    # Calculate the observed t-statistic
    t_obs = np.zeros((n_subjects, n_times))
    for t in range(n_times):
        t_obs[:, t] = ttest_rel(X_a[:, t], X_b[:, t]).statistic
    
    # Initialize cluster p-values
    cluster_pv = np.zeros((n_subjects, n_times))
    
    # Perform permutations
    for p in range(n_permutations):
        # Permute the data
        X_b_perm = X_b[np.random.permutation(n_subjects), :]
        
        # Calculate the permuted t-statistic
        t_perm = np.zeros((n_subjects, n_times))
        for t in range(n_times):
            t_perm[:, t] = ttest_rel(X_a[:, t], X_b_perm[:, t]).statistic
        
        # Calculate the max t-statistic over time for each subject
        t_perm_max = np.max(np.abs(t_perm), axis=1)
        
        # Determine clusters
        cluster_mask = np.zeros(n_subjects, dtype=bool)
        cluster_t = np.zeros(n_subjects)
        for i in range(n_subjects):
            if cluster_mask[i]:
                continue
            cluster_t[i] = t_perm_max[i]
            cluster_mask[i] = True
            for j in range(n_subjects):
                if np.abs(t_perm[j, np.argmax(np.abs(t_perm[j, :]))] - cluster_t[i]) < 0.1:
                    cluster_mask[j] = True
                    cluster_t[j] = cluster_t[i]
        
        # Store the max cluster t-statistic for each subject
        cluster_pv[:, :] = 0
        cluster_pv[cluster_mask] = t_perm_max[cluster_mask]
    
    # Calculate cluster p-values
    for t in range(n_times):
        cluster_pv[:, t] = np.sort(cluster_pv[:, t])[::-1]
        if t_obs[:, t] > 0:
            cluster_pv[:, t] = 1 / np.searchsorted(cluster_pv[:, t], t_obs[:, t])
        else:
            cluster_pv[:, t] = 1 - 1 / np.searchsorted(cluster_pv[:, t], -t_obs[:, t])
    
    # Apply Benjamini-Hochberg correction for multiple testing
    _, cluster_pv_corrected = smm.multipletests(cluster_pv.ravel(), method='bh')
    cluster_pv_corrected = cluster_pv_corrected.reshape(cluster_pv.shape)
    
    return t_obs, cluster_pv_corrected
```

In this code, the function `cluster_permutation_test` performs the following steps:

1.  Calculate the within-subject differences `diff` by subtracting `X_b` from `X_a`.
2.  Calculate the observed t-statistic `t_obs` for each time point by performing a paired t-test between `X_a` and `X_b` for each subject.
3.  Initialize the cluster p-values `cluster_pv` with zeros.
4.  Perform the specified number of permutations (`n_permutations`) and for each permutation:
    *   Permute the data `X_b` by randomly shuffling the subjects.
    *   Calculate the permuted t-statistic `t_perm` for each time point by performing a paired t-test between `X_a` and the permuted `X_b` for each subject.
    *   Determine the clusters by finding the max t-statistic over time for each subject and iteratively adding neighboring subjects to the cluster.
    *   Store the max cluster t-statistic for each subject in `cluster_pv`.
5.  Calculate the cluster p-values by sorting the permuted t-statistics for each subject and time point, and finding the rank of the observed t-statistic.
6.  Apply the Benjamini-Hochberg correction for multiple testing to the cluster p-values.

Note that this code assumes that the data is normally distributed. If your data is not normally distributed, you may need to use a non-parametric test or a permutation test with a different distribution.
