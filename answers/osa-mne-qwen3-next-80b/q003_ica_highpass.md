To fit an ICA object to your continuous EEG data with 10 components, use `mne.preprocessing.ICA` and call `.fit()` on your `raw` object. Here's the minimal code:

```python
import mne

ica = mne.preprocessing.ICA(n_components=10, random_state=97)
ica.fit(raw)
```

This initializes an ICA object with 10 components and fits it to your raw data. The `random_state` ensures reproducibility. After fitting, you can use `ica.plot_sources(raw)` or `ica.plot_components()` to inspect components before rejecting eye blink artifacts.

For best results, ensure your data is preprocessed (e.g., filtered 0.5–40 Hz) and bad channels are marked beforehand.

Follow-up suggestions:
1. How do I identify and reject eye blink components after fitting ICA?
2. Should I apply a bandpass filter before ICA, and if so, what range?
3. Can I save the fitted ICA object to disk for later use?
