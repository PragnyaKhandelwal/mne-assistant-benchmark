Load each file, then pass the list to `mne.grand_average()`:

```python
import mne

all_evoked = [mne.read_evokeds(fname)[0] for fname in fnames]  # one condition per file
grand_avg = mne.grand_average(all_evoked)
```

`read_evokeds` returns a list even when a file holds one dataset, so `[0]` extracts the `Evoked` object.

## Notes on bad channels

If participants marked different channels as bad, `grand_average` handles that through its arguments. Setting `interpolate_bads=True` interpolates the MEG/EEG bads from the good channels before averaging. Setting `drop_bads=True` removes any channel that is bad in at least one dataset. If you set neither, the output keeps every channel that was bad in any input marked as bad, with no interpolation or dropping applied. The grand_average.nave attribute will be equal to the number of datasets used to calculate the grand average.[1]

## Caveat

The result is a sensor-level average. Don't use it for source localization. For source estimates, compute the inverse on each subject's evoked and morph the source estimates to a common template before averaging.

## Follow-up options

- Do you want to interpolate or drop bad channels in the grand average?
- Would you like a plot of the grand average with its participant-level variability?
- Do you need to compare conditions, for example with `mne.combine_evoked` or a contrast across subjects?
