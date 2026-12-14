## Fit ICA (10 components)

ICA is sensitive to slow drifts, so the usual approach is to fit it on a copy of the data that is high-pass filtered at about 1 Hz. You can then apply the fitted `ica` to your original `raw` later.

```python
import mne
from mne.preprocessing import ICA

# Filtered copy used only for fitting (leaves `raw` untouched)
raw_for_ica = raw.copy().filter(l_freq=1.0, h_freq=None)

ica = ICA(n_components=10, method="fastica", max_iter="auto", random_state=97)
ica.fit(raw_for_ica)
```

## Notes

- **Unfiltered data:** Slow drifts can degrade the decomposition, which is why the 1 Hz high-pass is applied to the copy. Your original `raw` stays unfiltered. You can filter it separately for your analysis.
- **Bad channels:** Mark them in `raw.info['bads']` before fitting. By default, ICA fits only good channels.
- **Reproducibility:** `random_state` makes the result repeatable.
- **Reference:** If your EEG isn't average-referenced yet, ICA still runs, but check your reference choice for your pipeline.
- **Applying it later:** Once you've picked the blink components, call `ica.exclude = [...]` and then `ica.apply(raw)`.

I didn't verify these defaults against the docstring database. The search returned no `ICA` class entry. The advice follows the MNE ICA tutorial: https://mne.tools/stable/auto_tutorials/preprocessing/40_artifact_correction_ica.html

## Next steps
1. Find the blink components automatically with `ica.find_bads_eog(raw)`. This needs an EOG channel or a frontal proxy such as `Fp1`.
2. Inspect the components with `ica.plot_components()` and `ica.plot_sources(raw)`.
3. Is 10 components enough? I can show how to choose `n_components` by explained variance (for example `n_components=0.99`).
