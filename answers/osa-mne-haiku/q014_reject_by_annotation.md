You can build a boolean mask over the time axis from the `BAD_` annotations and compute the variance only on the samples that remain.

```python
import numpy as np

data = raw.get_data()  # shape (n_channels, n_times)
good = np.ones(raw.n_times, dtype=bool)

for onset, dur, desc in zip(raw.annotations.onset,
                            raw.annotations.duration,
                            raw.annotations.description):
    if desc.startswith('BAD_'):
        start = raw.time_as_index(onset, use_rounding=True)[0]
        stop = raw.time_as_index(onset + dur, use_rounding=True)[0]
        good[start:stop] = False

variances = data[:, good].var(axis=1)  # shape (n_channels,)
```

**Why this works**

- `time_as_index` expects times relative to the first sample, and annotation onsets use the same reference, so the indices line up with the rows of `get_data()`. Indices relative to first_samp corresponding to the times supplied.[1]
- Dropping the masked columns before computing `var` means only clean samples contribute.

**Simpler alternative**

`raw.get_data(reject_by_annotation='omit')` also removes annotated spans. However, segments annotated with description starting with 'bad' are omitted, so it would also drop any other description beginning with "bad" (e.g., lowercase `bad_...`).[2] The explicit mask above only targets the `BAD_` prefix you specified.

**Notes**

- `np.var` uses `ddof=0` by default. Pass `ddof=1` if you want the sample variance.
- The variances are in the channels' internal units (V for EEG, T for magnetometers, and so on).

Would you like me to show how to apply the same mask to epochs or to compute the variance in a specific unit?
