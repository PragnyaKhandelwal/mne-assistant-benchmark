To annotate each remaining epoch in the `raw` data, you can create annotations for each epoch start time in the original `raw` data. Here's a step-by-step guide to achieve this using the `mne` library:

1. Extract the start times of the remaining epochs.
2. Create annotations for these start times with the description 'kept'.
3. Add these annotations to the `raw` data.

Here's how you can do it:

```python
import mne

# Assuming 'epochs' is your MNE Epochs object and 'raw' is your MNE Raw object

# Extract the start times of the remaining epochs
epoch_start_times = epochs.times

# Create annotations for each epoch start time with the description 'kept'
annotations = mne.Annotations(
    onset=epoch_start_times,
    duration=epochs.times[1] - epochs.times[0],  # Assuming equal interval epochs
    description='kept'
)

# Add the annotations to the raw data
raw.set_annotations(annotations)

# Now you can plot the raw data and see the annotations
raw.plot()
```

### Explanation:
1. **Extract the start times of the remaining epochs**: `epochs.times` gives you the start times of the epochs.
2. **Create annotations**: `mne.Annotations` is used to create annotations. The `onset` parameter is set to the epoch start times, and the `duration` is set to the interval between epochs (assuming equal interval epochs). The `description` is set to 'kept'.
3. **Add the annotations**: `raw.set_annotations(annotations)` adds the annotations to the `raw` data.
4. **Plot the raw data**: `raw.plot()` will display the raw data with the annotations showing where each epoch starts.

This approach ensures that each remaining epoch in the `epochs` is marked in the original `raw` data for easy visualization.
