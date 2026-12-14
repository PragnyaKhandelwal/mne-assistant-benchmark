To parse the status channel from a BDF file in MNE-Python, you need to ensure the file is loaded with `read_raw_bdf()` and then inspect the channel types using `raw.get_channel_types()`. The status channel (often labeled as 'Status' or similar) is typically read as a 'stim' type channel, which contains trigger events.

Here’s a minimal example:

```python
import mne

raw = mne.io.read_raw_bdf('your_file.bdf', preload=True)
print(raw.ch_names)  # Check if status channel is present
status_ch = mne.find_events(raw, stim_channel='Status')  # Adjust name if needed
```

If the status channel isn’t automatically detected, you may need to manually specify its name or use `raw.info['ch_names']` to find the correct label. You can also visualize the raw data with `raw.plot()` to locate the status channel visually.

For more details on event detection and BDF handling, see:  
[Importing data from EEG devices](https://mne.tools/stable/auto_tutorials/io/20_reading_eeg_data.html)

Would you like help identifying the correct status channel name from your file, or interpreting the event codes?
