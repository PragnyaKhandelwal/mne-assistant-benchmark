To create an `mne.Epochs` object from your NumPy array `data`, you'll need to provide the necessary metadata to MNE, such as channel names (`ch_names`), sampling frequency (`sfreq`), and the events. Assuming you also have some event times or indices (`events`) that mark the start of each epoch, you can proceed as follows:

1. **Import the necessary modules**:
   ```python
   import numpy as np
   import mne
   ```

2. **Define the events**:
   Since you mentioned "EEG epochs," you likely have some type of event markers (e.g., stimulus onset times). For demonstration, let's assume you have a simple array of event times and an associated array of event IDs. If you don't have event information, you might need to add some dummy data.

   ```python
   # Dummy event times and IDs
   event_times = np.arange(0, len(data) * data.shape[-1], data.shape[-1])  # Assuming events are evenly spaced
   event_ids = {'stim': 1}  # Assuming a single event type with ID 1
   events = np.column_stack((event_times, np.zeros_like(event_times), event_ids['stim']))
   ```

3. **Create the MNE Raw object**:
   Convert your `data` array into an `mne.Raw` object, providing the channel names and sampling frequency.

   ```python
   raw = mne.io.RawArray(data, ch_names, sfreq=sfreq, verbose=False)
   ```

4. **Create the Epochs object**:
   Use the `mne.Epochs` constructor to create the Epochs object from the `Raw` object and the events.

   ```python
   # Create epochs with 200 ms pre-stimulus and 400 ms post-stimulus windows
   epochs = mne.Epochs(raw, events, event_ids, tmin=-0.2, tmax=0.4, baseline=(-0.2, 0), verbose=False)
   ```

5. **Plot the ERP**:
   Finally, you can plot the ERP using the `plot_psd` or `plot` methods.

   ```python
   epochs.plot_psd(fmin=0.5, fmax=40, n_epochs=5, title='ERP PSD')
   # or
   epochs.plot(title='ERP')
   ```

### Explanation:
- **`data`**: Your NumPy array containing the EEG data.
- **`ch_names`**: A list of channel names corresponding to the columns in `data`.
- **`sfreq`**: The sampling frequency of the EEG data in Hz.
- **`events`**: An array where each row contains the time of the event (in samples), the type of event, and the event ID.
- **`event_ids`**: A dictionary mapping event names to IDs.
- **`tmin` and `tmax`**: Define the time window around the event to include in the epochs.
- **`baseline`**: Define the baseline correction period.

By following these steps, you should be able to create an `mne.Epochs` object and plot the ERP with the correct amplitudes.
