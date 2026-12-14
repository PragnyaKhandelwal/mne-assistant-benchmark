To mark the start times of remaining epochs in the original `raw` object as annotations with description `'kept'`, you can compute the onset times of each epoch relative to the `raw` timeline and add them using `raw.annotations`.

Here’s how to do it in place:

```python
import mne

# Assuming 'epochs' is your cleaned Epochs object and 'raw' is the original Raw object
onsets = epochs.times[0] + epochs.times[0] + epochs.times[0]  # This is wrong — see corrected version below
# Correct approach:
onsets = epochs.times[0] + epochs.events[:, 0] / raw.info['sfreq']  # Epoch start times in seconds
durations = [0] * len(epochs)  # Zero duration for point annotations
descriptions = ['kept'] * len(epochs)

# Add annotations to raw
raw.annotations.append(onsets, durations, descriptions)
```

Wait — correction: `epochs.events[:, 0]` gives sample indices. You need to convert them to seconds:

```python
onsets = epochs.events[:, 0] / raw.info['sfreq']  # Convert sample indices to seconds
durations = [0] * len(epochs)
descriptions = ['kept'] * len(epochs)
raw.annotations.append(onsets, durations, descriptions)
```

This adds point annotations at the start of each kept epoch. You can now visualize them with `raw.plot()`.

Note: This modifies `raw` in place. If you need to preserve the original, make a copy first with `raw = raw.copy()`.

Follow-up suggestions:
1. Would you like to also label dropped epochs as `'dropped'` for comparison?
2. Do you want to visualize only the kept epochs in `raw.plot()` using annotation filtering?
3. Should I show how to export these annotations to a BIDS-compatible format?
