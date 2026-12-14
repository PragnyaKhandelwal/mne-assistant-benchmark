## 1️⃣ Within‑subject cluster‑permutation on time series  

```python
import numpy as np
from mne.stats import permutation_cluster_1samp_test

# difference per subject (20 × n_times)
X = X_a - X_b                     # shape (n_subjects, n_times)

# run a one‑sample cluster test on the differences
t_obs, clusters, cluster_pv, _ = permutation_cluster_1samp_test(
    X, n_permutations=5000,        # more permutations → more stable p‑values
    threshold=None,                # auto‑choose t‑threshold for p=0.05
    tail=0,                        # two‑tailed test
    out_type='mask')               # clusters returned as boolean masks
```

`permutation_cluster_1samp_test` expects the first dimension to index observations (subjects) and returns the observed statistic array (`t_obs`) and the cluster‑wise p‑values (`cluster_pv`).[1]

---

## 2️⃣ Sign‑flipping issue with `extract_label_time_course`  

When you call  

```python
label_tc = mne.extract_label_time_course(stc, labels, src, mode="mean_flip")
```  

the function flips vertex signs based on the dominant surface normal. This is appropriate for signed source estimates (e.g., fixed‑orientation dipoles) but **not** for non‑negative dSPM values, which can lead to subject‑specific sign reversals and a corrupted group average.[2]

### What to do  

- **Use `mode="mean"`** for dSPM, sLORETA, or eLORETA source estimates, which simply averages without sign‑flipping.[2]  
- If you need a signed representation (e.g., from a fixed‑orientation inverse), keep `mean_flip` or try `pca_flip`.  
- Optionally, verify the sign consistency across subjects by inspecting the first time point or the peak of each label’s time course before averaging.

```python
label_tc = mne.extract_label_time_course(stc, labels, src, mode="mean")
```

---

## Next steps you might try  

1. Visualize each subject’s label time course (e.g., `plt.plot(label_tc[i])`) to confirm sign consistency.  
2. If you prefer a signed metric, recompute the inverse with `pick_ori="normal"` and keep `mode="mean_flip"` or `mode="pca_flip"`.  
3. Run the cluster‑permutation on the label‑averaged data (e.g., `X = label_tc_a - label_tc_b`) to test condition effects at the ROI level.
