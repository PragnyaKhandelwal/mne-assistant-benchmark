### Disable baseline correction

`mne.Epochs` defaults to `baseline=(None, 0)`, which subtracts each epoch/channel’s mean from the start of the epoch through time zero.[1] Set `baseline=None` when creating the epochs, then store the returned array in `data`:

```python
epochs = mne.Epochs(raw, events, tmin=-0.2, tmax=0.5, baseline=None)
data = epochs.get_data()
```

If you already created `epochs` with the default baseline, recreate it from `raw` with `baseline=None`; the correction has already altered the data in that epochs object.[1]

If useful, I can also show how to check the array’s shape/units or select specific channels before storing it.
