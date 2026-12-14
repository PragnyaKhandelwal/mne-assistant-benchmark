By default, `mne.Epochs` applies baseline correction using the interval `(tmin, 0)` (i.e., from the start of the epoch to time zero), which removes the DC offset. To disable baseline correction and retrieve the raw, uncorrected data, set `baseline=None` in the `Epochs` constructor:

```python
epochs = mne.Epochs(raw, events, tmin=-0.2, tmax=0.5, baseline=None)
data = epochs.get_data()
```

This preserves the original DC levels as recorded in the raw data. You can verify this by comparing the mean of the pre-stimulus period before and after setting `baseline=None`.

For more details, see: [The Epochs data structure](https://mne.tools/stable/auto_tutorials/epochs/10_epochs_overview.html).

Would you like help verifying the baseline is truly unchanged, or plotting the raw vs corrected data for comparison?
