To mark where each remaining epoch starts in the original `raw` data as annotations with the description 'kept', you can follow these steps:

1. Extract the start times of the remaining epochs.
2. Convert these start times to annotations with the description 'kept'.
3. Add these annotations to the original `raw` data.

Here is a step-by-step guide with the corresponding code:

1. **Extract the start times of the remaining epochs:**
   - You can use the `epoch.events` attribute to get the event codes and times for the epochs.
   - Filter out the events that correspond to dropped epochs.
   - Extract the start times of the remaining epochs.

2. **Convert these start times to annotations:**
   - Use `mne.annotations_from_events` to create annotations from the start times.
   - Set the duration of each annotation to zero.

3. **Add these annotations to the original `raw` data:**
   - Use the `add_annotations` method of the `raw` object to add the new annotations.

Here is the code to achieve this:

```python
import mne

# Assuming 'epochs' is your Epochs object
events = epochs.events
sfreq = epochs.info['sfreq']

# Extract the start times of the remaining epochs
start_times = events[events[:, 2] == epochs.event_id['kept'], 0] / sfreq

# Convert the start times to annotations
annot = mne.annotations_from_events(
    events=[[start_time, 0, 'kept']] for start_time in start_times],
    sfreq=sfreq,
    event_desc='kept',
    first_samp=epochs.first_samp,
    orig_time=epochs.orig_time
)

# Add the annotations to the original raw data
raw = epochs.get_data()
raw.info['annotations'] = annot
```

This code will add annotations to the original `raw` data indicating the start of each epoch that was kept. You can then visualize these annotations in `raw.plot()` to see where each epoch starts.
