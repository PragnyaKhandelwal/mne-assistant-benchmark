To create an MNE Epochs object from your NumPy array, you can use the `MNE_epochs_from_array()` function from the `mne` library. However, since you have epoch data, you'll first need to rearrange it so it fits the `(n_epochs, n_channels, n_times)` structure MNE expects for epoch data.

Here's how you can do it:

```python
import mne

# Assuming data is your NumPy array, ch_names is your list of channel names,
# and sfreq is your sampling frequency
data = ...  # Your array of EEG epochs
ch_names = ...  # List of channel names
sfreq = ...  # Sampling frequency

# Ensure data is in the correct format for MNE
if data.ndim == 3:  # Check if it's already in the correct shape
    pass
else:
    data = data.transpose((0, 2, 1))  # If not, transpose it

# Create the MNE Epochs object
info = mne.create_info(ch_names, sfreq, ch_types='eeg')
epochs = mne.EpochsArray(data, info)
```

However, MNE typically expects epoch data to be in volts (or some other unit of amplitude), not microvolts. You'll need to ensure that your data is scaled appropriately. 

For the sake of completeness, here's a more detailed example that scales your data from microvolts to volts and then proceeds as above:

```python
import mne

# Assuming data is your NumPy array, ch_names is your list of channel names,
# and sfreq is your sampling frequency
data = ...  # Your array of EEG epochs
ch_names = ...  # List of channel names
sfreq = ...  # Sampling frequency

# Scale the data from microvolts to volts
data *= 1e-6  # Convert microvolts to volts

# Ensure data is in the correct format for MNE
if data.ndim == 3:  # Check if it's already in the correct shape
    pass
else:
    data = data.transpose((0, 2, 1))  # If not, transpose it

# Create the MNE Epochs object
info = mne.create_info(ch_names, sfreq, ch_types='eeg')
epochs = mne.EpochsArray(data, info)
```

This will create an `epochs` object that you can use for ERP plots and other analyses in MNE. Make sure your data is appropriately scaled and formatted before doing so.
