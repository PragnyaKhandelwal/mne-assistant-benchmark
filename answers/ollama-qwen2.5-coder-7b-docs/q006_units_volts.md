To create an MNE Epochs object from your EEG epochs data with the correct units and channel names, you can follow these steps:

1. Import the necessary libraries.
2. Create an `mne.Info` object with the channel names and sampling rate.
3. Create an `mne.EpochsArray` object with your data, the `mne.Info` object, and the sampling rate.

Here's how you can do it:

```python
import numpy as np
import mne

# Assuming data is your NumPy array with shape (n_epochs, n_channels, n_times)
# and ch_names is a list of channel names and sfreq is the sampling rate

# Step 1: Create an mne.Info object
info = mne.create_info(ch_names=ch_names, sfreq=sfreq, ch_types='eeg')

# Step 2: Create an mne.EpochsArray object
# Convert the data from microvolts to volts by dividing by 1e6
data_v = data / 1e6
epochs = mne.EpochsArray(data=data_v, info=info, tmin=0.0, event_id=None)

# Now epochs is an MNE Epochs object with the correct units and channel names
```

This will create an MNE Epochs object `epochs` with the correct units (volts) and channel names, which will allow ERP plots to show the right amplitudes.
