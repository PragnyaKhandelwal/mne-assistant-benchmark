Fit the ICA on a copy of your raw data that has been high-pass filtered at 1 Hz. Slow drifts in unfiltered EEG can dominate the decomposition, so the filter improves the fit. Filtering a copy also leaves your original `raw` unchanged, so you can still apply the ICA to it later.

```python
from mne.preprocessing import ICA

# High-pass a copy (1 Hz) for fitting; the original raw stays unfiltered
raw_for_ica = raw.copy().filter(l_freq=1.0, h_freq=None)

ica = ICA(n_components=10, random_state=97)
ica.fit(raw_for_ica)
```

`ICA.fit` runs the decomposition on the data you pass in. By default it uses good data channels (excluding reference MEG channels), and the `picks` argument lets you choose channels explicitly.[1] The `random_state` argument makes the result reproducible.

Once you've identified the eye-blink component(s), you can remove them from the original data with `ica.apply(raw)`, after setting `ica.exclude`.

Possible next steps:
- Identifying the blink component, either by plotting sources with `ica.plot_sources(raw)` or with `ica.find_bads_eog(raw)` if you have an EOG channel.
- Checking the component topographies with `ica.plot_components()`.
- Applying the ICA and checking the cleaned data.

For more background, see the [ICA tutorial](https://mne.tools/stable/auto_tutorials/preprocessing/40_artifact_correction_ica.html).
