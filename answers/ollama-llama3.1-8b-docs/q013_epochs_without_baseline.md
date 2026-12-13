To get the data without baseline correction, you can use the `detrend` parameter when creating the `Epochs` object. Set it to `None` to avoid detrending.

```python
epochs = mne.Epochs(raw, events, tmin=-0.2, tmax=0.5, detrend=None)
```

Then, when you call `epochs.get_data()`, you will get the data without baseline correction.

```python
data = epochs.get_data()
```
