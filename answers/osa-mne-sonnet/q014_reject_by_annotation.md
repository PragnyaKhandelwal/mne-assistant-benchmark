## Approach

Use `raw.get_data(reject_by_annotation=...)`. If `reject_by_annotation` is 'omit', segments annotated with a description starting with 'bad' are omitted.[1] If it is 'NaN', the bad samples are filled with NaNs. That covers your `BAD_` prefix.

## Code

```python
import numpy as np

data = raw.get_data(reject_by_annotation='omit')   # (n_channels, n_clean_samples)
variances = np.var(data, axis=1)                    # shape (n_channels,)
```

## Notes

- **Channel selection:** By default `picks=None` selects all channels, and that includes bad channels.[1] If you only want data channels, use `picks='data'`. This also changes the shape of `variances`.
- **Units:** By default, data are returned in SI units.[1] That means T for magnetometers, T/m for gradiometers and V for EEG. The variances are in those units squared.
- **Equivalent NaN version:** Use `get_data(reject_by_annotation='NaN')` with `np.nanvar(data, axis=1)`. This keeps the original sample positions, but you don't need it for plain variances.
- **Sample variance:** `np.var` uses `ddof=0` by default. Pass `ddof=1` if you want the unbiased estimate.
- **Preloading:** `get_data` should work without preloading, but loading the data first (`preload=True`) makes it faster.

## Next steps

- Do you want the variances only for specific channel types, for example `picks='eeg'`?
- Should I show how to flag outlier channels from these variances and add them to `raw.info['bads']`?
- Do you want to compute them on epochs instead, with `reject_by_annotation` handled in `mne.Epochs`?
