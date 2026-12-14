## Apply the average reference in place

You do **not** need to add a Cz channel. Re-reference the EEG channels that are present; because they share the original Cz reference, subtracting their average gives you an average reference over those recorded electrodes.

```python
raw.set_eeg_reference(ref_channels="average", projection=False)
```

`projection=False` applies the re-reference directly to the data; with `projection=True`, MNE would add a projector instead of immediately changing the data.[1] The `Raw` method updates `raw` in place, so no reassignment is needed.

This uses the good EEG channels in the file; mark any bad EEG channels in `raw.info["bads"]` first if they should not contribute to the average.[2] If you mean to include electrodes that were never recorded, their signals cannot be included in the average.
