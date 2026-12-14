You can perform a cluster-based permutation test for within-subject differences using `mne.stats.spatio_temporal_cluster_1samp_test` by treating the difference (`X_a - X_b`) as a single-sample dataset. Here's a focused example:

```python
import mne.stats
import numpy as np

# Compute within-subject difference: shape (n_subjects, n_times)
diff = X_a - X_b

# Perform cluster-based permutation test
T_obs, clusters, cluster_pv, H0 = mne.stats.spatio_temporal_cluster_1samp_test(
    diff, threshold=3.0, n_permutations=1000, tail=0, n_jobs=1
)

# Store results as requested
t_obs = T_obs
cluster_pv = cluster_pv
```

This test identifies spatio-temporal clusters where the mean difference significantly deviates from zero across subjects. Note: `spatio_temporal_cluster_1samp_test` expects 3D input `(n_samples, n_times, n_spaces)`, so if your data is 1D in space (i.e., one sensor or one source), you’ll need to add a dummy dimension: `diff = diff[:, :, np.newaxis]`.

For single-channel time courses, this is valid and commonly used for ERP analyses.

Follow-up suggestions:
1. Do you want to visualize the significant clusters?
2. Are your time courses from sensors or sources? This affects how you structure the input.
3. Would you like to apply a correction for multiple comparisons across time points?
