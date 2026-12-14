Pass the within-subject difference to `permutation_cluster_1samp_test`. This is a paired test: the first dimension should correspond to the difference between paired samples (observations) in two conditions.[1]

```python
import numpy as np
from mne.stats import permutation_cluster_1samp_test

X_diff = X_a - X_b  # shape (20, n_times): per-subject difference (a minus b)

t_obs, clusters, cluster_pv, H0 = permutation_cluster_1samp_test(
    X_diff,
    threshold=None,       # t-threshold for p = 0.05 with n_subjects - 1 df
    n_permutations=5000,
    tail=0,               # two-sided
    seed=0,
    out_type='mask',      # boolean masks per cluster, one per time point
)

# Clusters with p < 0.05 are significant
significant = [c for c, p in zip(clusters, cluster_pv) if p < 0.05]
```

## Outputs

- `t_obs`: the observed t-statistic at each time point, the array you asked for. Positive values mean `X_a > X_b`.
- `cluster_pv`: one permutation p-value per cluster found.
- `clusters`: the cluster masks, which you can use to locate the time windows.
- `H0`: the maximum cluster statistic from each permutation, which builds the null distribution.

## Notes

- Use `tail=0` for a two-sided test, or `tail=1`/`-1` for a one-sided hypothesis.
- If you want a threshold-free approach, pass a dict such as `{'start': 0, 'step': 0.2}` to `threshold`, which enables TFCE.
- With 20 subjects, `n_permutations=5000` gives reasonably stable p-values. Setting `seed` makes the result reproducible.

Follow-up options:
1. Do you want to plot `t_obs` with the significant clusters shaded against the time axis?
2. Do you need a one-sided test, or a comparison with a different threshold?
3. Is your data sensor-space or source-space? If it is spatiotemporal, I can point you to `spatio_temporal_cluster_1samp_test`.
