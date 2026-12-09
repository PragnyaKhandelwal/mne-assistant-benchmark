To achieve your goal of downsampling your EEG data from 1000 Hz to 250 Hz and then creating epochs from -0.2 to 0.5 seconds around all events, you can use the `mne` library in Python. Below is a step-by-step guide to accomplish this:

1. **Downsample the data** from 1000 Hz to 250 Hz.
2. **Create epochs** centered around the events with a duration of -0.2 to 0.5 seconds.

Here's how you can do it:

```python
import mne

# Assuming `raw` is your raw EEG data and `events` are your detected events
# Example data loading (replace with your actual data loading method)
# raw = mne.io.read_raw_fif('your_eeg_file.fif', preload=True)
# events = mne.find_events(raw)

# Downsample the data to 250 Hz
raw_resampled = raw.resample(250, npad='auto')

# Create epochs from -0.2 to 0.5 seconds around each event
# epochs = mne.Epochs(raw_resampled, events, event_id=None, tmin=-0.2, tmax=0.5, baseline=None)

# Optionally, if you want to exclude baseline correction:
epochs = mne.Epochs(raw_resampled, events, event_id=None, tmin=-0.2, tmax=0.5, baseline=None)

# Optionally, if you have a dictionary of event IDs:
# epochs = mne.Epochs(raw_resampled, events, event_id={'event_name': 1, 'another_event': 2}, tmin=-0.2, tmax=0.5, baseline=None)

# Now `epochs` contains your epochs data
```

### Explanation:
1. **Downsampling**:
   - `raw.resample(250, npad='auto')` downsamples the data to 250 Hz. The `npad='auto'` parameter automatically pads the data to maintain the same time length as the original data.

2. **Creating Epochs**:
   - `mne.Epochs` creates epochs from the downsampled data.
   - `tmin=-0.2` and `tmax=0.5` define the time window around each event.
   - `event_id=None` means all events will be included. If you have specific event IDs, you can pass a dictionary mapping event names to their corresponding IDs.

### Additional Notes:
- Ensure that your `events` are correctly labeled. If your events are labeled with specific IDs (e.g., 1 for stimulus, 2 for response), you can pass a dictionary to `event_id` to make the epochs more meaningful.
- If you need to include baseline correction, you can set the `baseline` parameter accordingly (e.g., `baseline=(None, -0.2)` for baseline correction from the start of the epoch to -0.2 seconds).

This code should give you the desired epochs from your EEG data, downsampled to 250 Hz and centered around the events.
