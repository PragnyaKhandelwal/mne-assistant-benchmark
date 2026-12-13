The issue you're experiencing after setting an average reference on your EEG data might be due to the fact that the bad channels are not being excluded from the average reference calculation. By default, when using `ref_channels='average'`, MNE-Python automatically excludes bad channels if they are properly set in `info['bads']`. However, if the bad channels are not being excluded, it could lead to artifacts in your data.

To fix this, you should ensure that the bad channels are properly excluded from the average reference calculation. You can do this by passing the list of bad channels to the `ref_channels` parameter as a dictionary with the bad channels mapped to an empty list. Here is an example code snippet that shows how to do this:

```python
import mne

# Assuming 'raw' is your Raw object and 'bad_channels' is the list of bad channels
bad_channels = ['A1', 'B1']  # Replace with your actual bad channels

# Set the average reference and exclude the bad channels
raw.set_eeg_reference(ref_channels={'': bad_channels}, projection=False, verbose='INFO')

# Apply the projection if needed
if projection:
    raw.apply_proj()
```

In this code, the `ref_channels` parameter is set to a dictionary with an empty string as the key and the list of bad channels as the value. This tells MNE-Python to exclude the bad channels from the average reference calculation. The `projection` parameter is set to `False` to ensure that the average reference is directly applied to the data.

After running this code, your EEG data should be correctly average-referenced, and the large noisy fluctuations should be gone.
