## Short answer

You can filter epochs, but it's usually better not to. You *can* filter Epochs, but you'll typically get edge artifacts.

A 1 Hz high-pass FIR filter in MNE has a default length of a few seconds. That is much longer than your 0.7 s epochs, so the filter's edge effects cover the whole epoch. MNE will usually warn you that the filter is longer than the signal.

## Recommended: filter the continuous Raw first

Filter before you epoch, so the edge effects fall outside your analysis window:

```python
raw.filter(l_freq=1.0, h_freq=40.0)   # on continuous data
events = mne.find_events(raw)
epochs = mne.Epochs(raw, events, tmin=-0.2, tmax=0.5,
                    baseline=(None, 0), preload=True)
```

## If you only have epochs

You can filter them directly, but only if the epochs are preloaded:

```python
epochs.load_data()
epochs.filter(l_freq=1.0, h_freq=40.0)
```

Check the result for edge artifacts. If the high-pass is the problem, you could re-epoch with a longer window (for example -1 to 1.5 s), filter, then crop:

```python
epochs_long.filter(1.0, 40.0)
epochs = epochs_long.crop(tmin=-0.2, tmax=0.5)
```

Filtering the epochs can also shift the baseline. If you filter after epoching, apply baseline correction afterwards with `epochs.apply_baseline((None, 0))`.

## Related discussion

There's a related forum discussion, see: [Edge effects and trial-based epoching](https://mne.discourse.group/t/edge-effects-and-trial-based-epoching/8790).

## Next steps

- Do you still have the raw data? If so, I can show how to re-epoch it.
- Do you need the 1 Hz high-pass for ICA only? In that case, fit ICA on a 1 Hz-filtered copy and apply it to less aggressively filtered data.
- Would you like the filtering tutorial, [Filtering and resampling data](https://mne.tools/stable/auto_tutorials/preprocessing/30_filtering_resampling.html), to see how to tune the filter transition bandwidth?
