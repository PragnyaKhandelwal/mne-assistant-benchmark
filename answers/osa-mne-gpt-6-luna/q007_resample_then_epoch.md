## Downsample and epoch

Pass the original `events` into `raw.resample` so MNE resamples the event sample indices along with the data.[1]

```python
raw, events = raw.resample(250, events=events)

epochs = mne.Epochs(
    raw,
    events,
    event_id=None,  # include all event codes
    tmin=-0.2,
    tmax=0.5,
    preload=False,  # keep epoch data out of memory until needed
)
```

`event_id=None` includes all event codes. If precise event timing is important, MNE generally recommends epoching at the original rate and downsampling the epochs instead, since resampling continuous data can shift trigger timing.[1]

I can also show how to **downsample after epoching**, **select specific event codes**, or **change the baseline correction**.
