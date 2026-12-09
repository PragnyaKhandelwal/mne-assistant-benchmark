To re-reference your EEG data to the average of all electrodes in MNE-Python, you can follow these steps:

1. Load your raw data.
2. Compute the average reference montage.
3. Apply the average reference to your data.
4. Save the updated data in the `raw` format.

Here is a step-by-step guide in Python using MNE-Python:

```python
import mne

# Load your raw data
raw = mne.io.read_raw_fif('path_to_your_raw_data.fif', preload=True)

# Compute the average reference montage
avg_ref = mne.channels.make_average_ref_montage(raw.info['ch_names'])

# Apply the average reference to your data
raw.apply_proj()  # Apply any existing projections
raw.set_eeg_reference(ref_channels=avg_ref.ch_names)

# Save the updated data in the raw format
raw.save('path_to_save_new_raw_data.fif', overwrite=True)
```

### Explanation:

1. **Load your raw data**: Use `mne.io.read_raw_fif` to load your EEG data. Make sure to set `preload=True` if you want to load all the data into memory at once.

2. **Compute the average reference montage**: Use `mne.channels.make_average_ref_montage` to create an average reference montage based on the channel names in your raw data.

3. **Apply the average reference**: 
   - First, apply any existing projections using `raw.apply_proj()`.
   - Then, use `raw.set_eeg_reference` to set the EEG reference to the average of all electrodes.

4. **Save the updated data**: Use `raw.save` to save the updated raw data to a new file. Set `overwrite=True` if you want to overwrite the existing file.

Make sure to replace `'path_to_your_raw_data.fif'` and `'path_to_save_new_raw_data.fif'` with the actual paths to your data files.

This will re-reference your EEG data to the average of all electrodes and save the result in the `raw` format.
