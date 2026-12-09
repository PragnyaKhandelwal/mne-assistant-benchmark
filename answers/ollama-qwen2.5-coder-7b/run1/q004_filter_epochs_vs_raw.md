Applying a band-pass filter to your EEG epochs in MNE-Python is a common preprocessing step to remove noise outside of the frequency band of interest. You can apply the filter directly to the epochs, which is generally a good practice because it takes into account the time structure of your data.

Here is how you can apply a 1-40 Hz band-pass filter to your epochs:

1. Import the necessary modules from MNE-Python.
2. Load your epochs.
3. Apply the band-pass filter to the epochs.

Here is a sample code to demonstrate this:

```python
import mne

# Assuming you have already loaded your raw data and created epochs
# For example:
# raw = mne.io.read_raw_fif('your_file.fif', preload=True)
# epochs = mne.Epochs(raw, events, event_id, tmin, tmax, preload=True)

# Define the frequency band of interest
low_cut = 1.0  # Hz
high_cut = 40.0  # Hz

# Apply the band-pass filter to the epochs
filtered_epochs = epochs.copy().filter(low_cut, high_cut)

# Now filtered_epochs contains the filtered epochs
# You can plot the filtered epochs to verify the filtering
filtered_epochs.plot()
```

### Explanation:
1. **Importing MNE-Python**: The `mne` module is imported to use its functions and classes.
2. **Loading Raw Data and Creating Epochs**: You should have already loaded your raw data and created epochs using MNE-Python. The example assumes you have these steps already completed.
3. **Defining the Frequency Band**: The low and high cutoff frequencies for the band-pass filter are defined.
4. **Applying the Band-Pass Filter**: The `filter` method is called on a copy of the epochs object. This method applies a zero-phase band-pass filter to the epochs, which is suitable for EEG data.
5. **Plotting the Filtered Epochs**: Optionally, you can plot the filtered epochs to visually verify the filtering effect.

This approach ensures that the filtering is applied consistently across all the epochs, taking into account the time structure of your data.
