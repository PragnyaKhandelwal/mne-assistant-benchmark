To compute the grand average across participants from individual `Evoked` files, use `mne.grand_average()` — it takes a list of `Evoked` objects and returns a single `Evoked` object representing the group average.

First, load each file into an `Evoked` object, then pass them to `grand_average`:

```python
import mne

evokeds = [mne.read_evokeds(fname, condition=0) for fname in fnames]
grand_avg = mne.grand_average(evokeds)
```

> Note: `mne.read_evokeds()` returns a list, so `condition=0` selects the first (and only) condition in each file. Ensure all files have the same channel layout and timing.

You can then plot or save the result:

```python
grand_avg.plot()
grand_avg.save('grand_average-ave.fif')
```

For more details, see: [The Evoked data structure](https://mne.tools/stable/auto_tutorials/evoked/10_evoked_overview.html).

Would you like help verifying channel consistency across participants or adding subject metadata?
