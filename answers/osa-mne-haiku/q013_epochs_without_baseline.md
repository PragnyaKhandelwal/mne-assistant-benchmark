The baseline correction comes from the `Epochs` default. The docstring says the default is (None, 0), i.e.[1] beginning of the data until time point zero. Subtracting that mean is what removes the DC offset.

Because baseline correction can be done multiple times, but can never be reverted once the data has been loaded.[1] you can't undo it on your existing object. Create the epochs again with `baseline=None`:

```python
epochs = mne.Epochs(raw, events, tmin=-0.2, tmax=0.5, baseline=None, preload=True)
data = epochs.get_data()  # raw, non-baseline-corrected values
```

Then `data` holds the array exactly as recorded, with no baseline subtraction. The `preload=True` argument loads the data into memory when the epochs are created.

If you need baseline correction later for a different analysis, you can apply it to a separate copy with `epochs.copy().apply_baseline((-0.2, 0))`, leaving the original uncorrected.

Would you like help with any of these next steps?
- Checking that your `raw` object has not been baseline-corrected or filtered in a way that also changes the DC level
- Verifying the shape of `data` (epochs × channels × times) for your analysis
- Choosing a baseline window if you decide to correct later
