To correctly extract events from your EEG data recorded with a BioSemi system and loaded with MNE-Python, you can use the `mne.find_events` function with appropriate parameters. Since you have a trigger channel named 'Status' and you are sending trigger codes 1, 2, and 3, you can specify these codes explicitly in the `stim_channel` parameter. Additionally, you can set the `min_duration` parameter to filter out any spurious events that might be detected due to noise or artifacts.

Here is the Python code to extract the correct events and store them in the `events` variable:

```python
import mne

# Assuming raw is your Raw object and 'Status' is the stim channel
events = mne.find_events(raw, stim_channel='Status', shortest_event=2, min_duration=0.002, verbose=True)

# Print the events to verify
print(events)
```

### Explanation:
- `stim_channel='Status'`: Specifies the channel from which to extract the events.
- `shortest_event=2`: Ensures that events are at least 2 samples long to avoid noise.
- `min_duration=0.002`: Filters out events that are shorter than 0.002 seconds (assuming a sampling rate of 1000 Hz).
- `verbose=True`: Enables verbose logging to help debug any issues.

This should give you a clean set of events corresponding to your trigger codes 1, 2, and 3.
