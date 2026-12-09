You can use the `re-reference` function from MNE-Python to re-reference the data to the average of all electrodes. Here's the code:
```python
from mne import re_reference

raw = re_reference(raw, ch_type='eeg')  # re-reference to average of all EEG channels
raw._data = re_reference._apply_reref(raw._data)  # re-reference to average of all channels
```
However, a more idiomatic way to do this would be:
```python
raw.set_eeg_reference(projection=True)
```
This will re-reference the EEG channels to the average of all channels. Note that `projection=True` is used to project the data onto the new reference, which is what you typically want when re-referencing.

After running this code, the `raw` object should have the EEG channels re-referenced to the average of all electrodes.
