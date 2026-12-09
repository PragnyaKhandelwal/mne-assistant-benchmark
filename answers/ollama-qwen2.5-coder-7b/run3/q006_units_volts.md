To create an MNE Epochs object from your EEG data and ensure that ERP plots show the correct amplitudes, you need to follow these steps:

1. Import the necessary MNE library.
2. Create an `Info` object that contains metadata about your data.
3. Create the `Epochs` object using the `Info` object and the data.

Here is how you can do it:

```python
import numpy as np
import mne

# Assuming data, ch_names, and sfreq are already defined
n_epochs, n_channels, n_times = data.shape

# Create an Info object
info = mne.create_info(ch_names, sfreq, ch_types='eeg')

# Create the Epochs object
epochs = mne.EpochsArray(data, info)

# Verify the creation of the Epochs object
print(epochs)
```

In this code:
- `mne.create_info(ch_names, sfreq, ch_types='eeg')` creates an `Info` object that contains the channel names, sampling frequency, and channel types (in this case, 'eeg').
- `mne.EpochsArray(data, info)` creates an `Epochs` object from the data and the `Info` object. This `Epochs` object can now be used for further analysis, including plotting ERP plots.

This will ensure that the ERP plots generated from the `epochs` object will show the correct amplitudes.
