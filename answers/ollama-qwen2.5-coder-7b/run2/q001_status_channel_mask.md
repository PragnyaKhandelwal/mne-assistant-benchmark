It sounds like there might be some issues with the trigger channel or the way you're extracting events. Here are some steps to help you correctly extract events from your EEG data using MNE-Python:

1. **Check the Trigger Channel**: Ensure that the 'Status' channel contains the correct trigger codes. You can visualize the trigger channel to inspect if the codes are correctly recorded.

2. **Define Event IDs**: Define the event IDs for the trigger codes you expect. In your case, it seems like you expect trigger codes 1, 2, and 3.

3. **Set Up the Trigger Channel**: Make sure the trigger channel is correctly identified and set up in your `raw` data.

4. **Extract Events**: Use the `find_events` function from MNE to extract events from the trigger channel.

Here's a step-by-step code snippet to help you achieve this:

```python
import mne

# Assuming `raw` is your loaded MNE Raw object and 'Status' is the trigger channel
# Define the event IDs
event_ids = {
    '1': 1,  # Replace '1' with the actual event code for 1
    '2': 2,  # Replace '2' with the actual event code for 2
    '3': 3,  # Replace '3' with the actual event code for 3
}

# Extract events
events = mne.find_events(
    raw,
    stim_channel='Status',  # The name of your trigger channel
    event_id=event_ids,
    initial_event=True,  # Include the first event if it's a valid trigger
    verbose=True,
)

# Check the events
print(events)
```

### Explanation:
- **`stim_channel='Status'`**: This specifies the name of the channel that contains the trigger codes.
- **`event_id=event_ids`**: This maps the trigger codes to their corresponding event IDs.
- **`initial_event=True`**: This includes the first event if it's a valid trigger. You can set this to `False` if you don't want to include the initial event.
- **`verbose=True`**: This prints out some information during the event extraction process.

### Additional Tips:
- **Visual Inspection**: After extracting events, you can visualize the events on a topographical plot to ensure they are correctly identified.
  
```python
# Plotting events on a topographical plot
raw.plot_events(events, color='red')
```

- **Check for Extra Events**: If you still see extra events, double-check the trigger channel for any artifacts or anomalies that might be causing false detections.

By following these steps, you should be able to correctly extract the events from your EEG data. If you still encounter issues, please provide more details about the data and any error messages you are seeing.
