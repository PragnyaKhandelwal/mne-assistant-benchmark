To re-reference your EEG data to the average of all electrodes, you can use the `mne.io.Raw.set_eeg_reference` method. Here's how you can do it:

```python
raw.set_eeg_reference(ref_channels='average')
```

This will re-reference the EEG channels in `raw` to the average of all electrodes. Note that `set_eeg_reference` modifies the data in-place, so you don't need to assign the result to a new variable.

However, as per the documentation, if the original reference electrode (Cz in this case) is not present in the file, you need to add it first using `mne.add_reference_channels`. Here's how you can do it:

```python
mne.add_reference_channels(raw, ref_channels=['Cz'], copy=False)
raw.set_eeg_reference(ref_channels='average')
```

In this case, we add Cz as a reference channel first, then re-reference to the average of all electrodes.
