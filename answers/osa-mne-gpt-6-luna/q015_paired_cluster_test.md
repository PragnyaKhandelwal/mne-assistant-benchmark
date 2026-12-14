## Paired cluster test over time

Subtract the conditions within each participant, then pass the resulting `(n_subjects, n_times)` array to `permutation_cluster_1samp_test`. Its default adjacency connects neighboring time points, and `tail=0` tests for effects in either direction.[1]

```python
import mne

t_obs, clusters, cluster_pv, H0 = mne.stats.permutation_cluster_1samp_test(
    X_a - X_b,
    n_permutations=10_000,
    tail=0,
)
```

`cluster_pv` contains one p-value per cluster in `clusters`; `t_obs` is the observed statistic at each time point. With this subtraction, positive effects mean `X_a > X_b`.

- Need help plotting significant clusters over time?
- Want a one-sided test or a different cluster-forming threshold?
