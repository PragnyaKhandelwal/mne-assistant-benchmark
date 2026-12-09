Here's a code snippet that should help you extract the correct events from your EEG data. This code snippet will correctly label the events based on the trigger codes.

```python
import mne

# Assuming raw is your loaded EEG data
events = mne.find_events(raw, shortest_event=1, min_duration=0.1, stim_channel='Status')
```

Here's what's happening in this code snippet:

- `mne.find_events()` is a function from MNE-Python that finds events in the EEG data based on certain criteria.
- `raw` is the variable that contains the EEG data you've loaded.
- `stim_channel='Status'` specifies the channel in which the trigger codes are sent.
- `shortest_event=1` and `min_duration=0.1` parameters help remove any extra events with very short durations.
- `events` will store the extracted events.

However, if you have a list of valid trigger codes and want to label them correctly, you can do the following:

```python
# Define valid trigger codes
valid_codes = [1, 2, 3]

# Label the events based on valid codes
events = mne.find_events(raw, shortest_event=1, min_duration=0.1, stim_channel='Status')
events = [(event_id, event_time, 0) for event_id, event_time in events if event_id in valid_codes]
```

In this code, we first find the events as before. Then we create a new list of tuples where each tuple contains the event id, time, and any other relevant information. We only keep events where the event id is in the list of valid codes. The 0 is a default for the 'trigger_code' field in the events array, which can be used later to analyze the events.

This way, you should get the correct events stored in the `events` variable.
