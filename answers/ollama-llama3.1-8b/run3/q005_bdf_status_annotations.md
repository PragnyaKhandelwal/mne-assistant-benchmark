Parsing the status channel of a BDF file in MNE-Python can be a bit tricky, but I'll guide you through the process.

**What is a status channel?**
A status channel in a BDF file is a special channel that stores information about the recording. It's not a regular EEG channel, but rather a channel that contains metadata about the recording.

**How to parse the status channel in MNE-Python**

To parse the status channel in MNE-Python, you'll need to use the `mne.io.read_raw_bdf` function. Here's an example:
```python
import mne

# Load the BDF file
raw = mne.io.read_raw_bdf('your_file.bdf', verbose=True)

# Get the status channel
status_channel = raw._raw_data.info['chs'][raw._raw_data.info['chs'].index({'name': 'status'})]

# Print the status channel values
print(status_channel['name'], status_channel['unit'], status_channel['ch_name'])
```
However, this approach may not work as expected, as the status channel is not a regular channel with a name, unit, and channel name. Instead, it's stored in the `info` attribute of the `Raw` object.

**The correct way to parse the status channel**

To correctly parse the status channel, you should use the `info` attribute of the `Raw` object and access the status channel using its index or name. Here's the correct way:
```python
import mne

# Load the BDF file
raw = mne.io.read_raw_bdf('your_file.bdf', verbose=True)

# Get the status channel info
status_info = raw.info['ch_names'].index('status')

# Print the status channel values
print(raw.info['ch_names'][status_info], raw.info['ch_units'][status_info], raw.info['ch_types'][status_info])
```
Alternatively, you can use the `info` attribute to access the status channel by its name:
```python
status_info = raw.info['ch_names'].index('status')
print(raw.info['ch_names'][status_info], raw.info['ch_units'][status_info], raw.info['ch_types'][status_info])
```
Note that the `status` channel is usually the last channel in the BDF file.

**Example use case**

Here's an example use case where you want to extract the status channel values and use them to filter the data:
```python
import mne

# Load the BDF file
raw = mne.io.read_raw_bdf('your_file.bdf', verbose=True)

# Get the status channel info
status_info = raw.info['ch_names'].index('status')

# Get the status channel values
status_values = raw.get_data()[status_info]

# Filter the data based on the status channel values
raw.filter(status_values > 0.5)
```
Remember to replace `'your_file.bdf'` with the path to your actual BDF file.

I hope this helps you parse the status channel of a BDF file correctly in MNE-Python!
