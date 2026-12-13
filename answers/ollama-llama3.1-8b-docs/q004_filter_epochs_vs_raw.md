No, you should not filter the epochs directly. Instead, you should filter the raw data from which the epochs were derived. This is because filtering should be applied to the raw, continuous data, not the epoched data, which is a collection of time windows (epochs) extracted from the raw data.

However, if you want to filter the epoched data, you can do it, but you should be aware that this is not the recommended approach. 

Here's how you would filter the epoched data:

```python
from mne import filters

# assuming 'epochs' is your epoched EEG data
filtered_epochs = filters.filter_data(epochs, l_freq=1.0, h_freq=40.0)
```

This will apply a 1-40 Hz band-pass filter to each epoch in the epoched data. However, keep in mind that this will modify the data in-place, meaning that the original data will be altered.

It's worth noting that if you apply a filter to epoched data, the phase will be altered, which can lead to difficulties in time-frequency analysis. 

If you want to preserve the phase, you should filter the raw data, not the epoched data.
