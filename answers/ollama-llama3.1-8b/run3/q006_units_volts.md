Here's how you can create an MNE Epochs object from your NumPy array. Note that you'll also need to create an `Info` object, which stores the metadata about your recording. We'll use the `pick_types` method to select the channels you're interested in. I assume that `ch_names` is a list of channel names and `sfreq` is the sampling frequency.

```python
import mne

# Assuming 'data' is your NumPy array, 'ch_names' is your list of channel names,
# and 'sfreq' is your sampling frequency.
info = mne.create_info(ch_names=ch_names, sfreq=sfreq, ch_types='eeg')

# Create an Epochs object from your data. We're selecting all channels by default.
epochs = mne.EpochsArray(data, info, tmin=0, tmax=None, events=None,
                         on_missing='raise', verbose=True)

# You might want to pick specific channels using 'pick_types'. For example, if you're
# interested in only EEG channels, you can use:
# epochs = epochs.pick_types(meg=False, eeg=True, eog=False, stim=False, ecog=False)
```

Now you can use the `epochs` object to create ERP plots with the correct amplitude scaling. You can use the `plot` method to view the ERP for a specific condition or the `plot_topomap` method to view the topography of the ERP. 

Make sure you have the MNE-Python library installed by running `pip install mne-python`.
