Re-referencing EEG data to the average reference is a common preprocessing step before source localization. Here's how you can do it with MNE-Python:

```python
import mne

# Assuming 'raw' is your EEG data in an MNE-Python raw object
raw_avg_ref = raw.copy().set_eeg_reference('average')
```

In the code above, `raw.copy()` creates a copy of your original data to avoid modifying the original object, and `set_eeg_reference('average')` applies the average reference re-referencing to the copy.

Note: This operation is performed on the data in place, so you don't need to assign the result back to `raw`.
