BioSemi systems use a 24-bit trigger channel, where trigger codes are encoded as bit patterns in the `Status` channel. The raw values you're seeing (e.g., 65536, 131072) are the full bit representations, not the event codes you sent. To extract the correct event codes, you need to decode the trigger bits using `mne.events_from_annotations()` or manually extract the bits from the `Status` channel.

Here’s the correct approach:

```python
import mne

# Extract events from the Status channel by decoding the bit pattern
events = mne.find_events(raw, stim_channel='Status', mask=0xFF, mask_type='and')
```

This uses `mask=0xFF` to isolate the lowest 8 bits, which contain the actual trigger codes (1, 2, 3) sent by your experiment. The `mask_type='and'` ensures only those bits are considered.

If you're using a newer version of MNE, you can also use:

```python
events, event_id = mne.events_from_annotations(raw)
```

But since BioSemi doesn’t always write annotations automatically, the `find_events` approach with masking is more reliable.

For more details, see: [Importing data from EEG devices](https://mne.tools/stable/auto_tutorials/io/20_reading_eeg_data.html).

Follow-up suggestions:
1. Should I show you how to visualize the extracted events on the raw data?
2. Do you need to map these event codes to meaningful labels (e.g., 'stim1', 'stim2')?
3. Are you using a custom BioSemi trigger configuration that requires a different mask?
