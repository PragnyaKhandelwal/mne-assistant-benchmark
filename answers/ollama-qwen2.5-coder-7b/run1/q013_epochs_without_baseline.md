To get the data exactly as recorded without baseline correction, you can access the raw data directly from the `Raw` object without creating epochs. Here's how you can do it:

1. First, ensure you have your `Raw` object named `raw`.
2. Then, you can access the raw data using the `get_data` method of the `Raw` object.

Here's an example:

```python
# Assuming 'raw' is your Raw object
raw_data = raw.get_data()
```

This will give you the raw data as recorded without any baseline correction. The `raw_data` array will have the shape `(n_channels, n_samples)`, where `n_channels` is the number of channels in your data and `n_samples` is the number of samples in your raw data.

If you specifically need the epochs data without baseline correction but still want to keep the epochs structure, you can create a new epochs object without applying baseline correction. Here's how you can do it:

1. Create the epochs without baseline correction.
2. Access the data directly from the epochs object.

Here's an example:

```python
# Create epochs without baseline correction
epochs = mne.Epochs(raw, events, tmin=-0.2, tmax=0.5, baseline=None)

# Access the data directly from the epochs object
epochs_data = epochs.get_data()
```

In this case, `epochs_data` will contain the data for each epoch as recorded, without any baseline correction applied.
