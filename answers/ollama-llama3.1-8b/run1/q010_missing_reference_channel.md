You can use the `set_eeg_reference` function from MNE-Python to re-reference your EEG data. Here's how you can do it:

```python
import mne

# Set the reference to the average of all electrodes
mne.set_eeg_reference(raw, ref_montage='average', verbose=True)
```

However, `ref_montage='average'` is not a valid option for `set_eeg_reference` with the `raw` object. You should use the `picks` parameter instead to select all EEG channels. Then you can re-reference them to the average of the selected channels. Here's the corrected code:

```python
import mne

# Select all EEG channels
picks = mne.pick_types(raw.info, eeg=True)

# Re-reference the selected channels to the average of the selected channels
raw.set_eeg_reference(picks=picks, ref_channels='average', verbose=True)
```

This will re-reference the EEG channels to the average of all EEG channels. The result will be stored in the `raw` object.
