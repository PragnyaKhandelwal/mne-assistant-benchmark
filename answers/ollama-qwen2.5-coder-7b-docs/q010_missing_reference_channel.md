To re-reference your EEG data to the average of all electrodes, you can use the `mne.add_reference_channels` function to add a reference channel filled with zeros and then use `mne.set_eeg_reference` to re-reference the data to this new average reference channel.

Here are the steps:

1. **Add a reference channel filled with zeros**:
   This channel will represent the average reference.

2. **Re-reference the data to the new average reference channel**.

Here's how you can do it in Python using MNE-Python:

```python
import mne

# Assuming 'raw' is your Raw object
# Step 1: Add a reference channel filled with zeros
mne.add_reference_channels(raw, ref_channels='average', copy=True)

# Step 2: Set the EEG reference to the new average reference channel
raw.set_eeg_reference(ref_channels='average', projection=True)
```

### Explanation:
1. **Adding a Reference Channel**:
   - `mne.add_reference_channels(raw, ref_channels='average', copy=True)`:
     - This function adds a new channel to the data that represents the average of all other EEG channels.
     - The `copy=True` parameter ensures that the data is copied and not modified in-place.

2. **Re-referencing to the Average Reference**:
   - `raw.set_eeg_reference(ref_channels='average', projection=True)`:
     - This function sets the EEG reference to the average of all channels.
     - `ref_channels='average'` specifies that the average reference should be used.
     - `projection=True` means that the average reference is added as a projection rather than directly applied to the data. This is useful if you want to apply the average reference later.

### Notes:
- If you want to apply the average reference directly rather than as a projection, you can set `projection=False`.
- Ensure that your data is preloaded before applying the re-referencing.

By following these steps, you can correctly re-reference your EEG data to the average of all electrodes using MNE-Python.
