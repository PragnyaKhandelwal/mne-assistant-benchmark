Certainly! To downsample your EEG data to 250 Hz and then create epochs from -0.2 to 0.5 seconds around all events using MNE-Python, you can follow the steps below:

1. Downsample the data.
2. Create epochs.

Here is a complete example:

```python
import mne

# Assuming `raw` is your MNE Raw object and `events` is your MNE Events object
# Example to load data (you should replace this with your actual data loading code)
raw = mne.io.read_raw_fif('your_file.fif', preload=True)
events = mne.find_events(raw)

# Downsample the data to 250 Hz
raw_downsampled = raw.copy().resample(250, npad='auto')

# Define the epoch times
tmin, tmax = -0.2, 0.5  # 200 ms before to 500 ms after the event

# Create epochs
epochs = mne.Epochs(raw_downsampled, events, event_id=None, tmin=tmin, tmax=tmax, baseline=None, preload=True)

# Verify the epochs
print(epochs)

# Optionally, save the epochs to a file
epochs.save('epochs.fif', overwrite=True)
```

### Explanation:

1. **Downsample the data**: 
   - `raw.resample(250, npad='auto')`: This downsamples the data to 250 Hz. The `npad='auto'` argument pads the data to avoid aliasing.

2. **Create epochs**:
   - `mne.Epochs`: This function creates epochs from the raw data around specified events. The `event_id=None` means that the epochs will include all events, `tmin=tmin`, and `tmax=tmax` define the time window before and after the event.

3. **Optional Saving**:
   - `epochs.save('epochs.fif', overwrite=True)`: This saves the epochs to a file for later use.

Make sure to replace `'your_file.fif'` with the path to your actual data file.

This should give you the epochs you need for further analysis.
