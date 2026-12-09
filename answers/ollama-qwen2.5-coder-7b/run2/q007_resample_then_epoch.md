To downsample your EEG data to 250 Hz and then create epochs from -0.2 to 0.5 seconds around all events, you can follow these steps using MNE-Python:

1. **Downsample the raw data to 250 Hz.**
2. **Create epochs from the downsampled data using the events.**

Here's a step-by-step guide to achieve this:

```python
import mne

# Assuming 'raw' is your MNE Raw object and 'events' is your MNE Events object
# First, downsample the raw data to 250 Hz
raw_downsampled = raw.resample(250, npad='auto')

# Now, create epochs from -0.2 to 0.5 seconds around all events
# Define the event times
event_times = events[:, 0] / raw_downsampled.info['sfreq']

# Define the epochs
epochs = mne.Epochs(raw_downsampled, events, event_id=events[:, 2], tmin=-0.2, tmax=0.5)

# If you want to save the epochs, you can do so
epochs.save('epochs.fif', overwrite=True)
```

### Explanation:

1. **Downsampling:**
   - `raw.resample(250, npad='auto')`: This downsamples the raw data to 250 Hz. The `npad='auto'` argument automatically calculates the padding needed to ensure the resampling is accurate.

2. **Creating Epochs:**
   - `event_times = events[:, 0] / raw_downsampled.info['sfreq']`: Converts the event times from samples to seconds in the downsampled data.
   - `mne.Epochs(raw_downsampled, events, event_id=events[:, 2], tmin=-0.2, tmax=0.5)`: Creates epochs from the downsampled data using the events. The `tmin` and `tmax` parameters specify the time window around each event.

3. **Saving Epochs:**
   - `epochs.save('epochs.fif', overwrite=True)`: Saves the epochs to a file named `epochs.fif`. You can change the filename as needed.

This code will give you epochs of 0.7 seconds (-0.2 to 0.5 seconds) around each event, sampled at 250 Hz, which should help you save memory while preserving the necessary information for further analysis.
