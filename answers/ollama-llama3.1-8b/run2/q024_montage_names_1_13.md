You can use the `set_montage` method of the `raw` object to add the template electrode positions. Here's how you can modify `raw` in place to add the template electrode positions using MNE-Python 1.13:
```python
import mne

# assume 'raw' is your EEG data object

# load the 10-20 system montage
montage = mne.channels.read_montage('standard_1005')

# set the montage for your raw data
raw.set_montage(montage)

# now you can plot topomaps
raw.plot_topomap()
```
This will modify your `raw` object in place by adding the electrode positions based on the 10-20 system.

Note: If you want to use a different montage, you can specify the file path to the montage file in the `read_montage` function.

Also, be aware that the `plot_topomap` method will use the electrode positions that you just set, so this will allow you to create topomaps with the correct electrode positions.

Here's a complete example:
```python
import mne

# load your EEG data
raw = mne.io.read_raw_eeg('your_file.eeg', preload=True)

# load the 10-20 system montage
montage = mne.channels.read_montage('standard_1005')

# set the montage for your raw data
raw.set_montage(montage)

# now you can plot topomaps
raw.plot_topomap()
```
