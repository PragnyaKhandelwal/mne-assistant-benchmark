Here's the code that should help you extract the events correctly:

```python
import mne

events = mne.find_events(raw, stim_channel='Status', mask=5, mask_type='and', uint_cast=True)
```

In this code:

- `raw` is your EEG data loaded with MNE-Python.
- `stim_channel='Status'` specifies that the trigger channel is called 'Status'.
- `mask=5` specifies the trigger codes you're interested in. Since the trigger codes are 1, 2, and 3, you can use a mask of 5 (binary representation: `00000101`).
- `mask_type='and'` specifies that you want to consider only the events where both the trigger value and the mask value match. In this case, it's enough to consider the mask value 5.

By setting `uint_cast=True`, you're casting the channel data to `uint16`, which should help fix the bug with STI101 and STI014 in Neuromag acquisition setups that use channel STI016.

The `events` variable will now hold the correct events array.
