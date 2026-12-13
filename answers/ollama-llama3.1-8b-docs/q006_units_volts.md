To create an MNE Epochs object from your NumPy array `data`, you need to specify the correct units of measurement for the EEG data. According to the documentation, the units for EEG channels are in Volts (V), which in this case is equivalent to microvolts (μV) since the values are already in microvolts.

Here's the code snippet to create the `epochs` object:

```python
import numpy as np
from mne import create_info, EpochsArray

# Your data
data = np.load('your_data.npy')  # load your data
ch_names = ['channel1', 'channel2', ...]  # channel names
sfreq = 1000  # sampling rate

# Create the info object
info = create_info(ch_names, sfreq, 'eeg')

# Create the epochs object
epochs = EpochsArray(data, info)
```

In this code, we use the `create_info` function to create an `mne.Info` object from the channel names and sampling rate. We then pass this `info` object along with the `data` array to the `EpochsArray` function to create the `epochs` object.

Note that we don't need to specify any additional parameters, as we've already accounted for the correct units of measurement (microvolts) in the `info` object. The resulting `epochs` object should have the correct units and should display the correct amplitudes in ERP plots.
