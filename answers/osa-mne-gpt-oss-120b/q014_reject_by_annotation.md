## Compute channel variances on clean data  

MNE’s `Raw.get_data` can drop samples that belong to annotations whose description starts with *bad* (case‑insensitive) via the `reject_by_annotation='omit'` argument. The returned array has shape `(n_channels, n_samples_clean)`, so a simple NumPy variance across the time axis yields the per‑channel values you need【src:7】.

### Code snippet
```python
import numpy as np

# Get only the clean (non‑BAD_) samples from the Raw object
clean = raw.get_data(reject_by_annotation='omit')   # (n_channels, n_clean_samples)

# Variance of each channel (axis = 1)
variances = np.var(clean, axis=1)                  # shape → (n_channels,)
```

* `reject_by_annotation='omit'` removes any segment whose annotation description begins with “BAD_” (the match is case‑insensitive).  
* `np.var(..., axis=1)` computes the variance for each channel separately.

## What to do next
1. **Inspect the result** – e.g., `print(variances)` or plot a histogram to spot outliers.  
2. **Use variances for channel selection** – you could flag channels with unusually high variance as candidates for removal.  
3. **Save or export** – store `variances` to a file (`np.save('variances.npy', variances)`) for later quality‑control steps.
