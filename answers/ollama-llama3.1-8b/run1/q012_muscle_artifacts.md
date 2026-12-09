You can use the `pick_types` function from MNE-Python to exclude muscle activity. First, let's find the indices of the events in the `events` array. Then, we will create an `Epochs` object from the raw data, excluding the muscle activity and making sure the epochs don't include the bursts.

```python
import numpy as np
import pandas as pd
import mne

# Find the indices of the events
event_ids = {'your_event_id': 'your_event_id'}
epochs = mne.Epochs(raw, events, event_id=event_ids, tmin=-0.2, tmax=0.5, baseline=(None, 0), preload=True)

# Exclude muscle activity
eventchans = epochs.info['ch_names']  # get channel names

# Find the channels that are likely to be muscle activity (e.g. those with 'M' in the name)
muscle_chans = [chan for chan in eventchans if 'M' in chan]

# Exclude the muscle activity from the epochs
epochs_muscle_excluded = epochs.copy().re referencing(reject={'eeg': 40e-6, 'mag': 4000e-12, 'grad': 4000e-12}, verbose=True).pick_channels(exclude=muscle_chans)

# Store the epochs in 'epochs'
epochs = epochs_muscle_excluded
```

Note: Replace `'your_event_id'` with the actual event ID in your data.

Also, note that in the `reject` function, we're rejecting EEG channels with an amplitude above 40 microvolts. You may need to adjust this value based on your data.

Please keep in mind that this is a basic approach. Muscle activity can be more complex and difficult to identify automatically. If you have a lot of noise in your EEG recordings, it may be worth to take a closer look at the data manually and mark the muscle activity manually.

You can also try using more advanced techniques such as:

- Removing muscle activity using independent component analysis (ICA)
- Using a band-pass filter to reduce muscle artifacts
- Using a machine learning approach to identify and remove muscle activity

Please let me know if you have any other questions!
