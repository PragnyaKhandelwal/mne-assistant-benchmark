Use `annotate_muscle_zscore` to mark the bursts as annotations, then build epochs with annotation-based rejection.

## Detecting the bursts

The function band-pass filters the data at high frequencies, takes the envelope, and z-scores it. Detects data segments containing activity in the frequency range given by ``filter_freq`` whose envelope magnitude exceeds the specified z-score threshold, when summed across channels and divided by ``sqrt(n_channels)``.[1] Detected segments are labeled `BAD_muscle`. For EEG, pass `ch_type='eeg'`.

```python
from mne.preprocessing import annotate_muscle_zscore

muscle_annot, scores = annotate_muscle_zscore(raw, threshold=4, ch_type='eeg')
raw.set_annotations(raw.annotations + muscle_annot)  # keep existing annotations
```

## Epoching with rejection

Epochs that overlap `BAD_*` annotations are dropped when `reject_by_annotation=True`, which is the default:

```python
import mne

epochs = mne.Epochs(raw, events, tmin=-0.2, tmax=0.5,
                    reject_by_annotation=True, preload=True)
print(epochs.drop_log_stats())
```

## Things to check

- **Sampling rate:** The default band is 110–140 Hz, so the data need a sampling rate comfortably above 280 Hz. Muscle artifacts are most noticeable in the range of 110-140 Hz.[2]
- **Threshold:** Adjust `threshold` by inspecting `scores` against your data. Lower values flag more segments.
- **Event alignment:** Dropped epochs shift the indices. Use `epochs.selection` to map back to your original `events`.

## Follow-up options

1. Would you like to see how to plot `scores` to choose a threshold?
2. Do you also need the epoch-level rejection thresholds (`reject=`) in addition to annotations?
3. Do your recordings have a sampling rate high enough for the 110–140 Hz band?
