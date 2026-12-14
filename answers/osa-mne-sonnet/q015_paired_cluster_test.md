## Approach

Use `mne.stats.permutation_cluster_1samp_test` on the paired differences. The first dimension of `X` should correspond to the difference between paired samples (observations) in two conditions, and the subarrays can be 1D time series.[1] The paired test is a one-sample test on `X_a - X_b`.

## Code

```python
import numpy as np
from scipy import stats
from mne.stats import permutation_cluster_1samp_test

X = X_a - X_b                      # (n_subjects, n_times)
n_subjects = X.shape[0]            # 20

# Two-tailed cluster-forming threshold, p < 0.05
threshold = stats.t.ppf(1 - 0.05 / 2, df=n_subjects - 1)

t_obs, clusters, cluster_pv, H0 = permutation_cluster_1samp_test(
    X,
    threshold=threshold,
    n_permutations=1024,
    tail=0,            # two-sided
    adjacency=None,    # 1D time axis: neighbouring samples are adjacent
    seed=42,
    out_type="mask",
)

# Significant clusters
for cl, p in zip(clusters, cluster_pv):
    if p < 0.05:
        print(cl[0], p)    # cl[0] is a slice or mask over time
```

## Notes

- `t_obs` has shape `(n_times,)`. It holds the t-statistic at each time point.
- `cluster_pv` has one p-value per cluster. These p-values are corrected for multiple comparisons over time, because the test compares each cluster's mass to the permutation distribution of the maximum cluster mass.
- With `tail=0`, positive and negative clusters are both tested. If you have a directional hypothesis, use `tail=1` or `-1`. In that case, pass a one-tailed threshold, `stats.t.ppf(1 - 0.05, df=n_subjects - 1)`, with the matching sign.
- `threshold=None` picks a t-threshold for p = 0.05 automatically. I set it explicitly so the two-tailed choice is clear.
- With 20 subjects there are 2²⁰ ≈ 1M possible sign flips. 1024 permutations is a reasonable default, but you can increase it for more precise p-values.

## Next steps
- Do you want to plot the clusters over the grand-average difference?
- Is your data multi-channel, so it needs `spatio_temporal_cluster_1samp_test` with an adjacency matrix?
- Would you like to try TFCE instead of a fixed cluster-forming threshold?
