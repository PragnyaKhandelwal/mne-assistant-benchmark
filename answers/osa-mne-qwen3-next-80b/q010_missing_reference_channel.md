To re-reference your EEG data from Cz to the average of all electrodes, use `raw.set_eeg_reference('average')`. This computes the mean across all EEG channels and subtracts it from each channel, effectively re-referencing to an average reference.

```python
raw.set_eeg_reference('average', projection=False)
```

The `projection=False` argument ensures the reference is applied directly to the data (not as a projector), which is appropriate if you want the result permanently stored in `raw`. MNE automatically excludes non-EEG channels (e.g., EOG, ECG) from the average calculation.

After this, you can verify the change by checking `raw.info['custom_ref_applied']`, which will be `True` if a custom reference was applied.
