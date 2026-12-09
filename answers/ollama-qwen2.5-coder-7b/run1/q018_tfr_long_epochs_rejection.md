In time-frequency analysis, dealing with edge effects due to long epochs can be challenging, especially when your window of interest is confined to a specific time range. If you want to avoid artifacts near the edges while keeping your signal of interest, you have a few options:

1. **Rejecting Only Within the Window of Interest**: This approach involves setting `reject_tmin` and `reject_tmax` to the edges of your window of interest. This way, the rejection process will only affect the parts of the signal that are outside your window, leaving your signal of interest intact.

    ```python
    from mne import Epochs

    epochs = Epochs(raw, event_id, tmin=-1, tmax=2, reject_tmin=-0.2, reject_tmax=0.8)
    ```

2. **Applying a Window Function**: You can also apply a window function to your data that zeroes out the edges, effectively masking out the unwanted parts of the epochs. This is a more advanced technique and requires careful selection of the window function to minimize artifacts.

3. **Shortening the Epochs**: If the edge artifacts are not too severe, you might consider shortening your epochs slightly, so that the edges are less noticeable. However, this might compromise the resolution of your time-frequency analysis.

4. **Using a Different Window Function for Time-Frequency Analysis**: Some time-frequency analysis techniques allow you to specify a different window function for the time-frequency decomposition than for the epochs. This can help in reducing edge effects while still capturing the relevant frequency content.

5. **Post-Processing**: After applying time-frequency decomposition, you can manually inspect the results and adjust them based on your knowledge of the artifacts. This is a more labor-intensive approach but can provide the most flexibility.

Here is an example of how you might apply the first approach in MNE-Python:

```python
import mne

# Load your data
raw = mne.io.read_raw_fif('your_data.fif')

# Define your event ID
event_id = {'event_type': 1}

# Define epochs with rejection limits for the window of interest
epochs = mne.Epochs(raw, events, event_id, tmin=-1, tmax=2, reject_tmin=-0.2, reject_tmax=0.8)

# Perform time-frequency analysis
tfr = mne.time_frequency.tfr_morlet(epochs, freqs=[10, 20, 30], n_cycles=3, return_itc=False)

# Plot the time-frequency results
tfr.plot()
```

In this example, `reject_tmin` and `reject_tmax` are set to `-0.2` and `0.8` respectively, ensuring that only the parts of the epochs outside this window are rejected. This should help you avoid edge effects while still capturing your signal of interest.
