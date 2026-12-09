Here's how you can downsample the EEG data and create epochs using `mne` library:
```python
import mne

# Downsample the raw data to 250 Hz
raw_downsampled = raw.resample(250)

# Extract epochs from the downsampled data
events['ids'] = events['id']  # Assuming 'id' is the event ID in your events array
epochs = mne.Epochs(raw_downsampled, events, tmin=-0.2, tmax=0.5, baseline=None, verbose=False)
```
In this code:

1. We downsample the EEG data to 250 Hz using the `resample` method.
2. We extract epochs from the downsampled data using the `Epochs` class from `mne`. We specify the `events` array as input, along with the `tmin` and `tmax` parameters to define the time window around each event.

Note that I assume your `events` array has the following structure:
```python
events = np.array([
    [event_id, 0, 0],  # Event ID, sample number, and condition (0 means no condition)
    [event_id, 1, 0],
    ...
])
```
Adjust the column names and values according to your specific use case.

Example use case:
```python
import mne
import numpy as np

# Sample EEG data
n_channels = 32
n_samples = int(1000 * 10)  # 10 seconds at 1000 Hz
raw = np.random.rand(n_channels, n_samples)
events = np.array([[1, 0, 0], [2, 1000, 0]])  # Two events at 1s and 2s

# Downsample and create epochs
raw_downsampled = raw.resample(250)
epochs = mne.Epochs(raw_downsampled, events, tmin=-0.2, tmax=0.5, baseline=None, verbose=False)
print(epochs.data.shape)  # (32, 1, 250) for 1 epoch
```
This code should help you create epochs from your downsampled EEG data. Let me know if you have any further questions or need additional assistance!
