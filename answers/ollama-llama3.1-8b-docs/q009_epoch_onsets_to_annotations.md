To mark the start of each remaining epoch in the original `raw` as annotations with the description 'kept', you can use the `mne.annotations_from_events` function as follows:

```python
import numpy as np

# Assuming 'events' is the events array and 'sfreq' is the sampling frequency
# of your raw data, and 'epochs' is the epochs object with the cleaned epochs.

# Get the event codes of the remaining epochs
event_codes = epochs.event_id.keys()

# Create a description map for event codes
event_desc = {k: 'kept' for k in event_codes}

# Convert the events to annotations
annotations = mne.annotations_from_events(events, sfreq, event_desc=event_desc)

# Add the annotations to the raw object in place
raw.set_annotations(annotations)
```

This will modify `raw` in place and mark the start of each remaining epoch with the description 'kept'.
