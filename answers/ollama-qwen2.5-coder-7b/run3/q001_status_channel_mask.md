It sounds like the issue with the trigger channel is likely due to noise or misalignment of the trigger signal. Here's a step-by-step Python code to help you extract the correct events from your EEG data using MNE-Python:

1. **Set the trigger channel**: Ensure that the trigger channel is correctly set in MNE-Python.
2. **Filter the data**: Use a bandpass filter to remove noise and artifacts from the data.
3. **Find events**: Use the `find_events` function to detect the trigger events.
4. **Inspect and clean events**: Optionally, you can inspect and clean the events to remove any unwanted or erroneous events.

Here is a sample code snippet to achieve this:

```python
import mne

# Assuming 'raw' is your MNE Raw object and 'Status' is the trigger channel
# 1. Set the trigger channel
raw.set_channel_types({'Status': 'stim'})

# 2. Filter the data (e.g., bandpass filter between 0.1Hz and 100Hz)
raw.filter(l_freq=0.1, h_freq=100, fir_design='firwin')

# 3. Find events using the trigger channel
# The threshold is usually set to 0.5, but you might need to adjust it based on your data
events, event_dict = mne.find_events(raw, stim_channel='Status', threshold=0.5, shortest_event=1)

# 4. Optionally, inspect and clean events
# You can visualize the events to inspect them
raw.plot_picks(picks='Status', events=events)

# Store the events in a variable
events = events

# If you need to save the events for later use
mne.write_events('events.fif', events)
```

### Explanation:
- **Setting the Trigger Channel**: `raw.set_channel_types({'Status': 'stim'})` ensures that the trigger channel is recognized as a stimulation channel.
- **Filtering**: The bandpass filter helps remove noise and artifacts, making it easier to detect the trigger events.
- **Finding Events**: `mne.find_events` detects the trigger events based on the threshold and shortest event length. You might need to adjust the `threshold` based on your data.
- **Inspecting Events**: `raw.plot_picks(picks='Status', events=events)` allows you to visualize the events to ensure they are correctly detected.

By following these steps, you should be able to extract the correct events from your EEG data. If you still encounter issues, you may need to further inspect the data and adjust the parameters accordingly.
