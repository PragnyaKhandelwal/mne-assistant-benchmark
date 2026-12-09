You can use the `MNE-Python` library to compute the grand average across participants. Here's a step-by-step guide:

```python
import mne

# Load each evoked file into a separate object
evoked_list = [mne.read_evokeds(fname) for fname in fnames]

# Compute the grand average
grand_avg = evoked_list[0].copy()
for evoked in evoked_list[1:]:
    grand_avg += evoked

# Average across all trials
grand_avg = grand_avg.mean()

# Save the grand average to a file (optional)
grand_avg.save('grand_average-ave.fif')
```

Here's what's happening:

1. We load each evoked file into a list using a list comprehension.
2. We compute the grand average by summing all the evoked objects in the list and dividing by the number of participants.
3. We average across all trials by taking the mean of the grand average.
4. Optionally, we save the grand average to a file.

Note that `evoked_list[0].copy()` is used to create a copy of the first evoked object, which we'll use as a template for the grand average. This is because `evoked_list[0]` is a view of the original file, and we don't want to modify the original data.
