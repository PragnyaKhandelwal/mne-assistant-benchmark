```python
import mne

# Fit ICA on a 1 Hz high-pass-filtered copy; `raw` remains unchanged.
raw_for_ica = raw.copy().filter(l_freq=1.0, h_freq=None)

ica = mne.preprocessing.ICA(
    n_components=10,
    random_state=97,
    max_iter="auto",
)
ica.fit(raw_for_ica)
```

The high-pass filter helps reduce slow drifts during ICA fitting. You can later use the fitted `ica` to identify blink components and apply the solution to the original `raw`; MNE’s ICA tutorial covers ocular-artifact repair.[1]

Possible next steps: identify blink components with `ica.find_bads_eog(...)`, review them with `ica.plot_components()`, or apply the ICA solution to `raw`.
