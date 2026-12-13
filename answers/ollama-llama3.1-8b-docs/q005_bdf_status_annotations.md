According to the documentation, if you have a BDF file and you want to parse the status channel correctly, you can use the `mne.io.read_raw_bdf` function to read the file and then use the `mne.find_events` function to find the events in the status channel.

Here's an example of how to do this:

```python
from mne import io

# Read the BDF file
raw = io.read_raw_bdf('path_to_your_bdf_file.bdf')

# Find the events in the status channel
events = io.find_events(raw, stim_channel='status')
```

Note that the `stim_channel` parameter in `find_events` can be set to `'status'` to specifically look for events in the status channel.

Also, note that the status channel in BDF files is encoded in 16-bit format, so you might need to perform some bitwise operations to get the correct event values. The documentation provides an example of how to do this:

```python
events[:, 2] &= (2**16 - 1)
```

This will mask off the high bits of the event values, giving you the correct event triggers.
