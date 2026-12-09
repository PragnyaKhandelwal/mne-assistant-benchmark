Re-referencing your EEG data from the Cz electrode to the average of all other electrodes can be done using the `mne` library in Python. Here's how you can do it:

1. First, import the necessary libraries.
2. Load your raw EEG data.
3. Compute the average of all electrodes.
4. Re-reference your data to this average.

Here's an example code snippet:

```python
import mne

# Load your raw EEG data
# Assuming 'your_eeg_file.fif' is the name of your file
raw = mne.io.read_raw_fif('your_eeg_file.fif', preload=True)

# Compute the average of all electrodes
average_ref = raw.get_data(picks='eeg').mean(axis=1)

# Re-reference the data to the average of all electrodes
raw.set_eeg_reference(ref_channels=average_ref, projection=True)

# Save the re-referenced data
raw.save('your_eeg_file_re-referenced.fif', overwrite=True)
```

This code will re-reference your EEG data to the average of all electrodes and save the result in a new file.

Note: The `projection=True` argument ensures that the re-referencing is done using a projection, which can help to maintain the spatial structure of the data.
