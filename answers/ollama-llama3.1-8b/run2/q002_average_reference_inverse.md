To re-reference your EEG data to the average reference, you can use the `re-reference` method in MNE-Python. Here's a simple example:

```python
import mne

# Assuming raw is your MNE-Python raw object
raw.re.reference('average')
```

This will re-reference your EEG data to the average reference, which can be useful for various analyses, including source localization.

However, if you want to re-reference only the channels that are not of interest for your analysis (e.g., EOG, ECG, or other non-neural channels), you can select them first and then re-reference the rest:

```python
raw.pick_channels(['EEG%d' % i for i in range(1, 64)])  # Pick EEG channels
raw.re.reference('average')
```

Alternatively, you can re-reference all channels except those you specify:

```python
raw.pick_channels(['EEG%d' % i for i in range(1, 64)])  # Pick EEG channels
raw.re.reference('average', exclude=['EOG', 'ECG'])
```

Remember that `re-reference` is an in-place operation, so it modifies the original `raw` object.
