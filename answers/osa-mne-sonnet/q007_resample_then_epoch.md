## Key pitfall: event timing

Your `events` sample indices refer to the 1000 Hz data. If you resample `raw` alone and reuse them, the epochs will be misaligned. The docs also warn that downsampling raw data effectively jitters trigger timings, so it is generally recommended to epoch and then downsample, as epoching downsampled data jitters triggers.[1]

## Option A: epoch first, then downsample (most accurate)

```python
epochs = mne.Epochs(raw, events, tmin=-0.2, tmax=0.5,
                    baseline=(None, 0), preload=True)
epochs.resample(250)
```

Epoching a preloaded `raw` at 1000 Hz uses memory only for the epoched segments, and `epochs.resample(250)` shrinks them afterwards. The catch is that `raw` still sits in memory at full size until you delete it.

## Option B: downsample raw first (maximum memory saving)

If you resample the continuous data, construct events on the original data.[1] You can then resample the event onsets jointly with the raw data through the `events` parameter, which returns a resampled copy. You already have `events`, so:

```python
raw_ds, events_ds = raw.resample(250, events=events)
epochs = mne.Epochs(raw_ds, events_ds, tmin=-0.2, tmax=0.5,
                    baseline=(None, 0), preload=True)
```

Note that `raw.resample` modifies `raw` in place, so `raw_ds` is the same object as `raw`. If you need the original, use `raw.copy()` first.

## Notes
- An anti-aliasing filter is applied before resampling, if appropriate.[1] I'd still low-pass filter below 125 Hz (Nyquist) yourself, e.g. `raw.filter(None, 100)`, before resampling.
- Pass `event_id` if you only want specific events, and `picks` if you only need some channels.

## Next steps
- Do you want to restrict epochs to specific event types with `event_id`?
- Do you want artifact rejection (`reject=`) added to the epochs?
- Do you need help choosing the baseline or the filter settings?
