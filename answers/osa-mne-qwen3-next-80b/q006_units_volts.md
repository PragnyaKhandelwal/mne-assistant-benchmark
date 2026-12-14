To create an MNE `Epochs` object from your NumPy array with correct amplitude scaling (microvolts), you need to define the `info` structure with channel names, sampling rate, and correct channel types (e.g., `'eeg'`). MNE expects EEG data in volts by default, so you must scale your data from microvolts to volts.

Here’s how to do it:

```python
import mne
import numpy as np

# Convert microvolts to volts
data_volts = data * 1e-6

# Create info object
info = mne.create_info(ch_names=ch_names, sfreq=sfreq, ch_types='eeg')

# Create Epochs object
epochs = mne.EpochsArray(data_volts, info)
```

This ensures ERP plots display amplitudes correctly (e.g., ~10 µV peaks will appear as 10e-6 V). You can later add event information or metadata if needed.

Follow-up suggestions:
1. Do you have event markers to define epoch triggers?  
2. Would you like to plot the average ERP to verify scaling?  
3. Are your channel names standard (e.g., 'Fz', 'Cz') or custom?
