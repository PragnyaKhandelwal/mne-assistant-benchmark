## Cause

`baseline` defaults to `(None, 0)`, i.e.[1] the beginning of the data until time point zero. Your call didn't pass `baseline`, so MNE subtracted the mean of the pre-stimulus interval from every channel in every epoch. That removed the DC offset.

## Fix

If `baseline` is `None`, no baseline correction is applied.[1] Pass it explicitly:

```python
epochs = mne.Epochs(raw, events, tmin=-0.2, tmax=0.5, baseline=None, preload=True)
data = epochs.get_data()  # shape (n_epochs, n_channels, n_times), unscaled by baseline
```

## Things to check

- **Filtering:** If you high-pass filtered `raw` earlier (e.g., `raw.filter(l_freq=1.0, ...)`), the DC offset is already gone before epoching. Baseline correction isn't the cause in that case.
- **Units:** `get_data()` returns SI units (V for EEG, T for magnetometers, T/m for gradiometers).
- **Rejected epochs:** Epochs dropped by `reject` or `flat` won't be in the array.
- **Verify:** `epochs.baseline` should now be `None`.

## Next steps
- Do you want to see how to apply a baseline later with `epochs.apply_baseline()`?
- Do you need the data in different units, or only certain channels via `picks`?
- Are you filtering the data? I can help check that the filtering preserves the DC component.
