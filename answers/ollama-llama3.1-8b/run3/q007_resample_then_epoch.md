You can use the following code to downsample your EEG signal to 250 Hz and then create epochs around your events:

```python
import mne

# Assuming raw is your EEG data and events is your event list
raw = raw.copy().resample(250)  # Downsample to 250 Hz
events = events.copy()  # Make a copy of events

# Create epochs around events
epochs = mne.Epochs(raw, events, tmin=-0.2, tmax=0.5, baseline=None, preload=True)
```

Here's what each line does:

* `raw.copy().resample(250)`: Downsample your EEG signal to 250 Hz. The `copy()` method is used to create a new copy of the data, rather than modifying the original.
* `events.copy()`: Make a copy of your event list. This is necessary because `mne.Epochs()` will modify the `events` list.
* `mne.Epochs(raw, events, tmin=-0.2, tmax=0.5, baseline=None, preload=True)`: Create epochs around your events. The parameters are:
	+ `raw`: The downsampled EEG data.
	+ `events`: The event list.
	+ `tmin`: The start time of the epoch (in seconds). In this case, it's -0.2 s before the event.
	+ `tmax`: The end time of the epoch (in seconds). In this case, it's 0.5 s after the event.
	+ `baseline`: The baseline time interval (in seconds). In this case, it's set to `None`, which means no baseline is applied.
	+ `preload`: Whether to preload the epochs into memory. In this case, it's set to `True`, which means the epochs will be loaded into memory.

Note that this code assumes that your event list contains the event IDs and timestamps. If your event list is in a different format, you may need to modify the code accordingly.
