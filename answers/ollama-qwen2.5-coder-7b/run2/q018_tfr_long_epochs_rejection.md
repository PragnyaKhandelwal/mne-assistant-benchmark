When performing time-frequency analysis, it's important to balance the need to avoid edge effects with the accuracy of your window of interest. If you are using long epochs (-1 to 2 seconds) to avoid edge effects but your window of interest is only -0.2 to 0.8 seconds, there are a few strategies you can consider:

### Option 1: Reject Only Within Your Window of Interest
Rejecting data only within your window of interest (i.e., setting `reject_tmin` and `reject_tmax` to -0.2 and 0.8 seconds, respectively) can help minimize the impact of edge artifacts on your analysis while preserving the integrity of your window of interest.

### Option 2: Use a Shorter Epoch Length
If you find that rejecting data within your window of interest is too aggressive, you might consider using a shorter epoch length that still allows you to avoid edge effects while maintaining a sufficiently long window of interest.

### Option 3: Combine Both Approaches
You could also consider a hybrid approach where you use a shorter epoch length but still apply some rejection criteria within your window of interest. This way, you can maintain a balance between avoiding edge effects and preserving the accuracy of your window of interest.

### Option 4: Use Frequency Filtering
Another approach is to apply frequency filtering to reduce noise and artifacts. This can help improve the quality of your data without significantly altering the time course of your signal.

### Option 5: Use Robust Statistics
Consider using robust statistics or methods that are less sensitive to outliers. This can help you maintain the integrity of your analysis even in the presence of artifacts.

### Example Code in Python (MNE-Python)
Here's an example of how you might set up your epochs and rejection criteria in Python using MNE-Python:

```python
import mne

# Load your data
raw = mne.io.read_raw_fif('your_data.fif', preload=True)

# Define epochs parameters
event_id = {'your_event': 1}  # Replace with your event ID
tmin, tmax = -1.0, 2.0  # Full epoch time
reject = {'eeg': 300e-6}  # Define rejection criteria for EEG data

# Create epochs
epochs = mne.Epochs(raw, events, event_id, tmin, tmax, reject=reject, baseline=None)

# Define window of interest for analysis
win_tmin, win_tmax = -0.2, 0.8

# Create epochs for time-frequency analysis within the window of interest
win_epochs = mne.Epochs(raw, events, event_id, win_tmin, win_tmax, reject=reject, baseline=None)

# Perform time-frequency analysis
tfr = mne.time_frequency.tfr_morlet(win_epochs, freqs=np.arange(1, 40, 1), n_cycles=2, return_itc=False)

# Plot time-frequency representation
tfr.plot()
```

In this example, `epochs` will be created with the full epoch length (-1 to 2 seconds) and used for rejection, while `win_epochs` will be created with the shorter window of interest (-0.2 to 0.8 seconds) for time-frequency analysis.

Choose the approach that best balances your need to avoid edge effects with the accuracy of your window of interest.
