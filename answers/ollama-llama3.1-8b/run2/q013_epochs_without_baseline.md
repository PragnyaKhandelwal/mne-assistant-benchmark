To get the uncorrected data from `epochs` with the DC offset, you can use the `get_data()` method without applying baseline correction. However, by default, `epochs` will automatically subtract the baseline. 

To avoid baseline correction, you need to pass `tmin` and `tmax` as `None` when creating the `epochs`. However, since you've already created your `epochs`, you can't directly change this. 

Here's a workaround:

```python
# Assuming 'epochs' is your MNE epochs object
data = epochs.get_data()
```

This will return the uncorrected data as recorded, including the DC offset. 

However, if you need to do this often, you might want to reconsider creating `epochs` without baseline correction from the start. But if you only need it for one specific case, this should work.

If you want to avoid `epochs` removing the DC offset altogether, consider setting the baseline to a large value, which is essentially equivalent to not applying baseline correction:

```python
epochs = mne.Epochs(raw, events, tmin=-1e6, tmax=1e6)
data = epochs.get_data()
```

This will remove the baseline correction, but it might not be the most efficient way if you're working with large datasets.

### Note:

The `get_data()` method returns a 2D array where each row is a single epoch (in the time dimension) and each column is a channel. This means the resulting data will have shape `(n_epochs, n_channels, n_times)`.
