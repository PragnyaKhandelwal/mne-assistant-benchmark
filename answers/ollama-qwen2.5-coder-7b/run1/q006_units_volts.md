To create an `MNE` Epochs object from your EEG data and ensure that ERP plots show the correct amplitudes, you need to follow these steps:

1. Import the necessary libraries.
2. Create an `Info` object that contains metadata about the dataset.
3. Use the `Info` object to create an `Epochs` object from your data.

Here's a step-by-step guide to achieve this:

```python
import numpy as np
import mne

# Assuming your data, ch_names, and sfreq are already defined
# data: (n_epochs, n_channels, n_times)
# ch_names: list of channel names
# sfreq: sampling rate in Hz

# Step 1: Create an Info object
info = mne.create_info(ch_names=ch_names, sfreq=sfreq, ch_types='eeg')

# Step 2: Create an Epochs object
epochs = mne.EpochsArray(data, info)

# Optionally, you can set the event information if you have it
# epochs.events = events
# epochs.event_id = event_id

# Now you can plot ERP data
epochs.plot()
```

In this code:
- `mne.create_info` is used to create an `Info` object that contains metadata about your dataset, including the channel names, sampling rate, and channel types.
- `mne.EpochsArray` is used to create an `Epochs` object from your data. The `Info` object is passed as the second argument to this function.
- `epochs.plot()` can be used to visualize the ERP data.

Make sure that your `data` is in the correct units (microvolts in this case) and that your `ch_names` and `sfreq` are correctly defined. If you have event information, you can also set `epochs.events` and `epochs.event_id` to properly label your epochs.
