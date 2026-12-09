To apply a 1-40 Hz band-pass filter to your epochs in MNE-Python, you should filter the epochs directly. Filtering the raw data before creating epochs can sometimes lead to artifacts or other issues. Here’s how you can do it:

1. **Load your EEG data** (if not already done).
2. **Create epochs**.
3. **Apply the band-pass filter** to the epochs.

Here is an example code snippet:

```python
import mne

# Load your raw EEG data (replace 'path_to_your_raw_data' with the actual path)
raw = mne.io.read_raw_fif('path_to_your_raw_data', preload=True)

# Set the montage (if not already set)
raw.set_montage('standard_1020')

# Apply a band-pass filter directly to the raw data
raw.filter(l_freq=1.0, h_freq=40.0, fir_design='firwin')

# Create epochs
event_ids = {'stim': 1}  # Define the event ID for your stimulation
events = mne.find_events(raw, stim_channel='STI 014')
tmin, tmax = -0.2, 0.5  # Define the time window for epochs
epochs = mne.Epochs(raw, events, event_ids, tmin, tmax, baseline=(None, 0), reject=None)

# Now 'epochs' contains the filtered data
```

### Explanation:

1. **Loading Raw Data**: `mne.io.read_raw_fif` is used to load the raw EEG data. Make sure to replace `'path_to_your_raw_data'` with the actual path to your data file.

2. **Setting Montage**: The montage is set to 'standard_1020'. If your data uses a different montage, you should replace it accordingly.

3. **Filtering Raw Data**: `raw.filter(l_freq=1.0, h_freq=40.0, fir_design='firwin')` applies a band-pass filter with low-frequency cut-off at 1 Hz and high-frequency cut-off at 40 Hz. The `fir_design='firwin'` parameter specifies the type of filter design.

4. **Creating Epochs**: `mne.Epochs` is used to create epochs from the filtered raw data. Make sure to define the `event_ids`, `events`, `tmin`, `tmax`, and any other parameters as needed for your specific dataset.

By filtering the epochs directly, you ensure that the filtering is applied consistently across all epochs and reduces the risk of artifacts that could arise from filtering the raw data before epoching.
