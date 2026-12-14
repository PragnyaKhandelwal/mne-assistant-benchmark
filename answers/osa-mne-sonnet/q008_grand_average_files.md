## Grand average

Read each file into an `Evoked` object, then pass the list to `mne.grand_average`.

```python
import mne

evokeds = [mne.read_evokeds(fname, condition=0) for fname in fnames]
grand_avg = mne.grand_average(evokeds)
```

Each file holds one condition, so `condition=0` returns a single `Evoked`. Without it, `read_evokeds` returns a list, and you would end up with a list of lists.

## What `grand_average` does

- For `Evoked` data, it interpolates bad channels according to the `interpolate_bads` parameter.[1] If that is True, the output contains the good channels plus the bad channels interpolated from the good MEG/EEG channels.
- If you set `drop_bads=True`, it drops every channel marked bad in any dataset.[1] If you set neither option, every channel that is bad in at least one input stays marked as bad, with no interpolation or dropping.
- `grand_avg.nave` equals the number of datasets averaged, so it is the number of participants, not the number of trials.[1]

## Caveats

- The inputs need matching channels, time points, and sampling rate. If participants differ, use `mne.equalize_channels(evokeds)` first. Resample or crop the evokeds if their time axes differ.
- Don't use a grand average evoked for source localization.[1] Localize sources per participant, then morph the source estimates to a common template such as `fsaverage`.

## Next steps
- Do you want to compare conditions? I can show how to build a difference wave with `mne.combine_evoked`.
- Do you want to plot the result with `grand_avg.plot_joint()` or `mne.viz.plot_compare_evokeds`?
- Do you want group statistics, such as a cluster permutation test across participants?
