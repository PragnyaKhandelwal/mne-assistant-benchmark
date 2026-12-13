You can use the `mne.channels.make_standard_montage` function to create a standard montage for your EEG channels, and then apply it to your `raw` object using the `mne.io.Raw.set_montage` method. Here's how you can do it:

```python
from mne import channels, io
from mne.channels import make_standard_montage

# Make a standard 10-20 montage
montage = make_standard_montage(kind='standard_1020')

# Apply the montage to your raw object
raw.set_montage(montage, match_case=True, on_missing='raise')
```

This will update the electrode positions in your `raw` object to match the positions defined in the `montage`. Note that we set `match_case=True` to match the channel names exactly, and `on_missing='raise'` to raise an error if any channels have missing coordinates.

After applying the montage, you should be able to plot topomaps using the `mne.viz.plot_topomap` function.
