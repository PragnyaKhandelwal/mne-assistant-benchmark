The issue you're facing is likely due to the way you're applying the average reference to your EEG data. When you set the average reference, MNE-Python re-references all the channels to the average of all other channels. This can introduce noise in the data, especially if there are channels with large amplitude differences.

Here's what you can do to fix it:

```python
# Assuming raw is your EEG data
from mne import io
from mne.datasets import sample

# Load sample data
data_path = sample.data_path()
raw_fname = data_path + '/MEG/sample/sample_audvis_trunc_raw.fif'

raw = io.read_raw_fif(raw_fname)

# Apply the average reference using the 'average' method
raw.set_eeg_reference(projection=True, ch_type='all')
raw = raw.pick_types(meg=False, eeg=True)

# Now, you can set the average reference again, but this time without re-referencing all channels
raw.set_eeg_reference(projection=True, ch_type='average')

# Now, raw should be correctly average-referenced
```

However, if you want to apply the average reference only to the EEG channels (not to the MEG channels), you can do it like this:

```python
# Assuming raw is your EEG data
from mne import io
from mne.datasets import sample

# Load sample data
data_path = sample.data_path()
raw_fname = data_path + '/MEG/sample/sample_audvis_trunc_raw.fif'

raw = io.read_raw_fif(raw_fname)

# Set the average reference only to the EEG channels
raw.set_eeg_reference(projection=True)

# Now, raw should be correctly average-referenced
```

In this code, `set_eeg_reference` is used instead of `set_eeg_reference` and `pick_types` is used to select only the EEG channels.

However, the most straightforward way to apply the average reference is to use the `reorder_channels` method followed by `set_eeg_reference`:

```python
# Assuming raw is your EEG data
from mne import io
from mne.datasets import sample

# Load sample data
data_path = sample.data_path()
raw_fname = data_path + '/MEG/sample/sample_audvis_trunc_raw.fif'

raw = io.read_raw_fif(raw_fname)

# Reorder the channels so that EEG channels come first
raw.reorder_channels(raw.ch_names[:len(raw.ch_names)//2] + raw.ch_names[len(raw.ch_names)//2:])

# Now, you can set the average reference
raw.set_eeg_reference(projection=True)
```

In this code, `reorder_channels` is used to move the EEG channels to the beginning of the channel list, and then `set_eeg_reference` is used to apply the average reference. This way, you avoid re-referencing all channels, which can introduce noise.
