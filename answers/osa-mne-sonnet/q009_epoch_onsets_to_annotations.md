## Approach

`epochs.events[:, 0]` holds each kept epoch's event sample index. These indices are relative to the start of the recording, so they include `raw.first_samp`. The epoch start is the event time plus `epochs.tmin`.

```python
import mne

sfreq = raw.info["sfreq"]  # use raw's sfreq (epochs may be decimated)
onset = epochs.events[:, 0] / sfreq + epochs.tmin   # seconds since recording start
duration = epochs.tmax - epochs.tmin                # or 0 for just a tick mark

# Annotation onsets must be in the same time frame as raw.annotations
if raw.info["meas_date"] is None:
    onset = onset - raw.first_time   # relative to first sample

kept = mne.Annotations(
    onset=onset,
    duration=duration,
    description="kept",
    orig_time=raw.info["meas_date"],
)
raw.set_annotations(raw.annotations + kept)   # in place, keeps existing annotations
raw.plot()
```

## Notes

- **Keeping existing annotations:** `raw.annotations + kept` preserves any annotations already on `raw`, such as `BAD_` segments. Use `raw.set_annotations(kept)` instead to replace them.
- **Time frame:** if `raw.info['meas_date']` is set, annotation onsets are relative to `meas_date`. That equals `events[:, 0] / sfreq`, so no `first_samp` correction is needed. If it's `None`, onsets are relative to `first_samp`, which is why the code subtracts `raw.first_time`.
- **Overlapping annotations:** with a nonzero duration, overlapping epochs produce overlapping annotations. Set `duration=0` if you only want a marker at each epoch start.
- **Check:** `epochs.selection` gives the indices of the kept epochs in the original events array. It's useful for verifying that you annotated the right ones.

## Next steps

- Do you want the dropped epochs annotated too, for example as `'dropped'`? I can show how to build them from the original `events` array.
- Do you want to color the `'kept'` annotations in `raw.plot()`?
- Are you using `decim` or resampling on the epochs? I can show how that affects the sample indices.
