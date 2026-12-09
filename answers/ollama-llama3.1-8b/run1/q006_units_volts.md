To create an MNE Epochs object, you'll need to import the `mne` library and use its `Epochs` class. Here's a code snippet to achieve this:
```python
import mne

# Assuming data is your NumPy array with shape (n_epochs, n_channels, n_times)
# and ch_names is a list of channel names
# and sfreq is the sampling rate

# Create an Info object with the channel names
info = mne.create_info(ch_names=ch_names, sfreq=sfreq, ch_types='eeg')

# Convert the data to a format expected by MNE
data = data.transpose((0, 2, 1))  # Swap axes to (n_epochs, n_times, n_channels)

# Create an Epochs object
epochs = mne.EpochsArray(data, info, tmin=0, tmax=None, baseline=(None, 0))

# Make sure the data is in volts (MNE expects this)
epochs.data *= 1e-6  # Convert microvolts to volts
```
Here's what's happening:

1. We create an `Info` object using `mne.create_info`, which takes the channel names, sampling rate, and channel types (we use 'eeg' for EEG).
2. We transpose the data to swap the axes, so that the shape is (n_epochs, n_times, n_channels). This is what MNE expects.
3. We create an `Epochs` object using `mne.EpochsArray`, passing in the data, `info` object, and some additional parameters. We set `tmin` to 0 and `tmax` to `None`, which means the data will be from the beginning to the end of each epoch.
4. Finally, we convert the data from microvolts to volts by multiplying by `1e-6`.

With this `epochs` object, you should be able to plot ERPs using MNE's `plot` functions.
