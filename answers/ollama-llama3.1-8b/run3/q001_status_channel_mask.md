To extract the correct events from your EEG data recorded with a BioSemi system and loaded with MNE-Python, you need to follow these steps:

1.  **Identify the trigger channel**: Ensure that you have correctly identified the trigger channel, which is 'Status' in your case.
2.  **Define the trigger codes**: Determine the actual trigger codes used in your experiment. You mentioned codes 1, 2, and 3.
3.  **Create an event dictionary**: Define a dictionary that maps the trigger codes to the corresponding event types.
4.  **Extract events**: Use the `pick_types` method to select the trigger channel, then `event_id` to map the trigger codes to event types, and finally `events` to extract the events.

Here's the Python code to achieve this:

```python
import mne

# Assuming raw is your EEG data with the trigger channel 'Status'
events = mne.find_events(raw, stim_channel='Status')

# Define the trigger codes and their corresponding event types
event_id = {'1': 1, '2': 2, '3': 3}  # Example trigger codes and event types

# Extract events
events = mne.events_from_annotations(raw, event_id=event_id)
events = events[0]  # Events is an array of shape (n_events, 3)
```

However, the `mne.events_from_annotations` function is meant for annotation files, not for directly extracting events from the raw data. Therefore, you should use the first approach with `mne.find_events`.

To get events with the correct trigger codes, you should also add a condition to select only the events corresponding to the trigger codes 1, 2, and 3. You can do this using a list comprehension or the `np.where` function.

Here's the corrected code:

```python
import mne

# Assuming raw is your EEG data with the trigger channel 'Status'
events = mne.find_events(raw, stim_channel='Status')

# Define the trigger codes and their corresponding event types
event_id = {'1': 1, '2': 2, '3': 3}  # Example trigger codes and event types

# Extract events
events = events[np.where((events[:, 2] == event_id['1']) |
                        (events[:, 2] == event_id['2']) |
                        (events[:, 2] == event_id['3']))]
```

In this code, `events[:, 2]` selects the third column of the events array, which contains the trigger codes. The `np.where` function selects only the events corresponding to the trigger codes 1, 2, and 3.

Remember to adjust the `event_id` dictionary according to the actual trigger codes used in your experiment.
