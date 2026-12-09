To retrieve the raw data from `mne.Epochs` without applying baseline correction, you can access the `get_data()` method with the `baseline=None` parameter. This will return the data in the same format as it was recorded. Here's how you can do it:

```python
data = epochs.get_data(baseline=None)
```

This will store the raw data from your epochs in the `data` variable without any baseline correction applied.
