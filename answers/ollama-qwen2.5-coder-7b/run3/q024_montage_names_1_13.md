To add electrode positions to your raw data using the standard 10-20 system in MNE-Python, you can use the `add_eeg_reference` method to set the reference electrode and then use the `set_eeg_positions` method with the appropriate coordinates. Here's how you can do it:

```python
import mne

# Assuming 'raw' is your raw data object
# First, set the reference electrode (e.g., 'Fz')
raw.set_eeg_reference('Fz')

# Next, set the electrode positions using the standard 10-20 system
# MNE-Python provides a dictionary with the standard 10-20 positions
standard_1020 = mne.io.standard_1020_positions

# Select only the positions that are present in your raw data
positions = {ch: standard_1020[ch] for ch in raw.ch_names if ch in standard_1020}

# Set the positions to the raw data
raw.set_eeg_positions(positions)

# Now you can plot topomaps
raw.plot_topomap(times=0.1, ch_type='eeg')
```

This code snippet sets the reference electrode to 'Fz', updates the electrode positions based on the standard 10-20 system, and then plots topomaps at `t=0.1` seconds. Make sure to adjust the times and channel types according to your specific needs.
