## Fit ICA on your EEG `Raw`

1. **High‑pass filter first** – ICA is sensitive to slow drifts, so a 1 Hz high‑pass filter is recommended before fitting【src:7】.  
2. **Create and fit** – instantiate `ICA` with `n_components=10` and call `.fit()` on the filtered copy【src:11】.

```python
import mne
from mne.preprocessing import ICA

# 1. Filter to remove low‑frequency drifts (keep original raw unchanged)
raw_filt = raw.copy().filter(l_freq=1.0, h_freq=None)

# 2. Fit ICA with 10 components
ica = ICA(n_components=10, max_iter="auto", random_state=97)
ica.fit(raw_filt)          # fitted ICA stored in variable `ica`
```

*The `ica` object now holds the decomposition; you can later identify blink components with `ica.find_bads_eog(raw)` and remove them via `ica.apply(raw)`.*

---

### Next steps you might try
- **Detect and exclude blink ICs:** `eog_inds, _ = ica.find_bads_eog(raw); ica.exclude = eog_inds`.
- **Inspect component topographies:** `ica.plot_components(picks=eog_inds)`.
- **Apply the cleaning to the original (unfiltered) data:** `clean_raw = raw.copy(); ica.apply(clean_raw)`.
