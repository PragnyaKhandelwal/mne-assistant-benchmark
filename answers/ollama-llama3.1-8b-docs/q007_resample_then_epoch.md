To answer the question, we will use the MNE-Python documentation to find the correct parameters and function calls to downsample the raw EEG data to 250 Hz and then create epochs from -0.2 to 0.5 s around all events.

First, we need to downsample the raw EEG data to 250 Hz using the `mne.io.Raw.resample` function. According to the documentation, we need to specify the new sample rate (`sfreq`) as 250 Hz.

```python
# Downsample raw EEG data to 250 Hz
raw_resampled = raw.resample(sfreq=250.0)
```

Next, we need to create epochs from -0.2 to 0.5 s around all events. We already have the `events` extracted using `mne.find_events`. We can use the `mne.Epochs` function to create the epochs. The `events` array should have the format `(n_events, 3)`, where each row is an event with the format `(event_id, onset, duration)`. We need to specify the `events` array and the time window for the epochs.

```python
# Create epochs from -0.2 to 0.5 s around all events
tmin, tmax = -0.2, 0.5
epochs = mne.Epochs(raw_resampled, events, tmin=tmin, tmax=tmax)
```

Note that the `events` array is used directly as input to the `mne.Epochs` function. The `raw_resampled` object is the downsampled raw EEG data.

The final `epochs` object will contain the epochs from -0.2 to 0.5 s around all events in the downsampled raw EEG data.

Here is the complete code:

```python
# Downsample raw EEG data to 250 Hz
raw_resampled = raw.resample(sfreq=250.0)

# Create epochs from -0.2 to 0.5 s around all events
tmin, tmax = -0.2, 0.5
epochs = mne.Epochs(raw_resampled, events, tmin=tmin, tmax=tmax)
```
