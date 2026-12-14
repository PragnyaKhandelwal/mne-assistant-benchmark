## Downsample first, then epoch

Pass your `events` into `raw.resample()` so the event onsets are rescaled to the new sample grid:

```python
raw, events_250 = raw.resample(250, events=events)
epochs = mne.Epochs(raw, events_250, tmin=-0.2, tmax=0.5, preload=True)
```

Use `events_250` rather than the original `events`, because the original sample numbers refer to the 1000 Hz grid. `resample()` returns the resampled `raw` and a new events array, and it leaves your original `events` array unchanged.

## A timing caveat

The MNE docs warn that downsampling raw data effectively jitters trigger timings.[1] They generally recommend not to epoch downsampled data, but instead epoch and then downsample.[1] If precise latencies matter for your analysis, the more accurate order is:

```python
epochs = mne.Epochs(raw, events, tmin=-0.2, tmax=0.5, preload=True)
epochs.resample(250)
```

This still reduces memory after epoching, though the full 1000 Hz epochs are in memory briefly while you build them. Epoching at full rate and then resampling is the cleaner choice when timing precision matters. Downsampling first is fine for quicker processing if small timing shifts are acceptable.

## Follow-up options

- Should I check whether your event triggers are short enough to be affected by resampling?
- Would you like help with baseline correction or rejection thresholds for these epochs?
- Do you want to check the sampling rate and epoch count after creation?
