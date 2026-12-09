You can use the `pick_types` function from MNE-Python to select the EEG channels and remove muscle activity channels. Then, use the `events` to create epochs and filter out the epochs that contain muscle activity.

Here's a sample code snippet that should achieve what you're looking for:
```python
import mne

# Select the EEG channels
eeg_channels = [ch for ch in raw.info['ch_names'] if ch.startswith('EEG')]

# Pick the EEG channels
raw_picked = raw.copy().pick_types(eeg=True, eeg=eeg_channels, stim=False, eog=False)

# Find the muscle activity channels
muscle_channels = [ch for ch in raw.info['ch_names'] if ch.startswith('EMG') or ch.startswith('MUSC')]

# Remove muscle activity channels from the raw data
raw_clean = raw_picked.copy().pick_types(eeg=True, eeg=eeg_channels, stim=False, eog=False, emg=False, musc=False)

# Create epochs from the cleaned raw data
epochs = mne.Epochs(raw_clean, events, tmin=-0.2, tmax=0.5, baseline=(None, 0))

# Save the epochs
epochs.save('epochs.fif')
```
However, if you want to remove epochs that contain muscle activity within the specified time window, you can use the `reject` function to reject epochs that have excessive muscle activity. Here's an updated code snippet:
```python
# Reject epochs with excessive muscle activity
epochs_rejected = epochs.reject_tfrs(muscle_channels, threshold=5e-6)

# Save the rejected epochs
epochs_rejected.save('epochs_rejected.fif')

# Remove the rejected epochs from the original epochs
epochs_clean = epochs.drop(epochs_rejected)

# Save the cleaned epochs
epochs_clean.save('epochs_clean.fif')
```
Note that you'll need to adjust the `threshold` value in the `reject_tfrs` function to suit your specific needs.

Also, make sure to check the `raw.info['ch_names']` list to ensure that the muscle activity channels are correctly identified.

This should give you a clean set of epochs that don't include muscle activity.
