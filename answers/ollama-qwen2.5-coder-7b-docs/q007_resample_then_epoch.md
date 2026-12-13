To downsample your EEG `raw` data from 1000 Hz to 250 Hz and then create epochs from -0.2 to 0.5 seconds around all events, you can follow these steps using MNE-Python:

1. **Downsample the raw data**: Use the `resample` method to reduce the sampling frequency.
2. **Create epochs**: Use the `Epochs` class to create epochs around the events.

Here is a step-by-step implementation:

```python
import mne

# Assuming `raw` is your raw data object and `events` is the array of events you extracted
# Example:
# raw = mne.io.read_raw_fif('path_to_your_file.fif', preload=True)
# events = mne.find_events(raw, stim_channel='STI 014')

# Step 1: Resample the raw data to 250 Hz
resampled_raw = raw.resample(250, npad='auto')

# Step 2: Create epochs from -0.2 to 0.5 seconds around all events
epochs = mne.Epochs(resampled_raw, events, tmin=-0.2, tmax=0.5)

# The epochs object now contains the epochs data
print(epochs)
```

### Explanation:
1. **Resampling**:
   - `resample(250, npad='auto')`: This method resamples the data to 250 Hz. The `npad='auto'` parameter ensures that the data is padded to make the resampling process more efficient, typically by padding to a power of two.
   
2. **Creating Epochs**:
   - `mne.Epochs(resampled_raw, events, tmin=-0.2, tmax=0.5)`: This creates epochs centered around each event in the `events` array. The `tmin` and `tmax` parameters define the time window around each event. Here, `tmin=-0.2` and `tmax=0.5` means the epochs will span from 0.2 seconds before to 0.5 seconds after each event.

### Notes:
- Ensure that your events are correctly extracted before resampling.
- If your events are not centered around zero (i.e., they start at non-zero samples), you may need to adjust the `tmin` and `tmax` parameters accordingly.
- The resulting `epochs` object can be used for further analysis, such as averaging over epochs, statistical tests, etc.

By following these steps, you efficiently downsample your data and create epochs for further analysis in MNE-Python.
