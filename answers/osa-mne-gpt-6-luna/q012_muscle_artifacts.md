## Detect muscle bursts and reject affected epochs

`annotate_muscle_zscore` detects likely muscle-artifact segments from high-frequency EEG activity and returns them as annotations; its default band is 110–140 Hz.[1] Add those annotations to `raw`, then create epochs with annotation-based rejection enabled. Any epoch overlapping a `BAD_muscle` annotation is dropped, so affected epochs won’t be included in `epochs`.

```python
muscle_annot, scores = mne.preprocessing.annotate_muscle_zscore(
    raw, ch_type="eeg", threshold=4, filter_freq=(110, 140)
)
raw.set_annotations(raw.annotations + muscle_annot)

epochs = mne.Epochs(
    raw, events, event_id=None, tmin=-0.2, tmax=0.5,
    reject_by_annotation=True, preload=True
)
```

The detector uses band-pass-filtered signal envelopes to identify bursts, and its threshold may need adjustment for your data.[2] Check the annotations (for example, with `raw.plot()`) and tune the threshold or frequency band if needed. Ensure the band’s upper edge is below the recording’s Nyquist frequency; if not, choose a suitable lower band.

This rejects the **whole epoch** if it overlaps a marked burst; it does not remove only the burst from an otherwise retained epoch.

- Want help choosing a detection band for your sampling rate?
- Need a snippet to inspect how many epochs were dropped?
- Are your bursts visible in a particular EEG frequency range?
