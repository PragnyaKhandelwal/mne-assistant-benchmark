## Detect the bursts

`mne.preprocessing.annotate_muscle_zscore` creates annotations for segments that likely contain muscle artifacts.[1] It band-pass filters the data at 110–140 Hz and takes the Hilbert envelope.[2] It then z-scores the envelope, sums it across channels and divides by √n_channels. Because muscle artifacts last several hundred milliseconds, it low-pass filters the result at 4 Hz to remove transient peaks. Segments above the threshold are annotated as `BAD_muscle`.[2]

## Exclude them from epochs

`mne.Epochs` has `reject_by_annotation=True` by default. Epochs that overlap any annotation whose description starts with `BAD` are dropped. So you only need to add the annotations to `raw` before epoching.

```python
import mne
from mne.preprocessing import annotate_muscle_zscore

annot_muscle, scores = annotate_muscle_zscore(
    raw, ch_type="eeg", threshold=4, min_length_good=0.1, filter_freq=(110, 140)
)
raw.set_annotations(raw.annotations + annot_muscle)

epochs = mne.Epochs(
    raw, events, tmin=-0.2, tmax=0.5,
    baseline=(None, 0), reject_by_annotation=True, preload=True,
)
epochs.plot_drop_log()  # see how many epochs were lost to BAD_muscle
```

## Things to check

- **Sampling rate:** the 110–140 Hz band requires a sampling rate comfortably above 280 Hz. For lower rates, choose a different `filter_freq`.
- **Threshold:** the right value depends on your data, so inspect the result. Plot `scores` against the threshold, and use `raw.plot()` to check the annotations.
- **Order of steps:** run detection on data that hasn't been low-pass filtered below about 140 Hz. Filter for analysis afterwards, or filter a copy.
- **Bad channels:** mark them first, because they can distort the z-scores.
- **Event IDs:** if `events` contains several event types, pass `event_id` explicitly to use all of them.

## Next steps
- Do you want to repair the bursts (for example with ICA) instead of dropping those epochs?
- Do you want help picking the threshold from the `scores` trace?
- Should I show how to check which epochs were dropped because of `BAD_muscle`?
