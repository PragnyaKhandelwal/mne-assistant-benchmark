The phenomenon you are describing is often called "baseline wander" or "drift". It is a common issue in EEG recordings, especially with scalp electrodes, where the signal can be affected by various factors such as muscle activity, movement, and changes in the electrical conductivity of the scalp.

When you apply average referencing, the voltage of each channel is shifted so that the average of the channel voltages is set to zero. However, this can sometimes introduce large noise fluctuations, especially if the channels have different noise characteristics.

To fix this issue, you can use a more robust referencing method, such as re-referencing to the average of all channels (also known as the common average reference) after the data has been pre-processed. This can help to reduce the noise fluctuations.

Here is an example of how to do this using the MNE-Python library:

```python
import mne

# ... (rest of your code)

# Set the average reference
raw.set_eeg_reference(projection=True)

# ... (rest of your code)

# Re-reference to the common average reference
raw.set_eeg_reference(projection=True)
```

However, a more elegant solution would be to use the `set_channel_types` method to set the type of each channel to 'eeg', which will automatically apply the correct referencing:

```python
import mne

# ... (rest of your code)

# Set the channel types
raw.set_channel_types({'EEG': 'eeg'})

# ... (rest of your code)
```

This will apply the correct referencing for EEG channels, which is typically a common average reference, but with the noise reduced by applying a spatial filter (PCA or ICA) before referencing.

Note: If you want to keep the original channel types, you can use the `copy` method to create a new raw object with the correct referencing:

```python
import mne

# ... (rest of your code)

# Create a new raw object with the correct referencing
raw_avg_ref = raw.copy().set_eeg_reference(projection=True)
```
