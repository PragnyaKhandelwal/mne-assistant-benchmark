`epochs.events` contains the events for the epochs that remain. Convert each event sample to a time relative to `raw`’s first sample, then add `epochs.tmin` to get the epoch’s **start**. `raw.annotations.append()` modifies the annotations in place.[1]

```python
import numpy as np

sfreq = raw.info["sfreq"]
onsets = (epochs.events[:, 0] - raw.first_samp) / sfreq + epochs.tmin

raw.annotations.append(
    onset=onsets,
    duration=np.zeros(len(onsets)),  # point markers
    description="kept",
)
```

This preserves existing annotations and adds a zero-duration `"kept"` marker for each retained epoch. You can then inspect them in `raw.plot()`.

If you want to mark each epoch’s **full time span** instead of just its start, use `duration=epochs.tmax - epochs.tmin` for each marker. I can also show how to handle annotations on a cropped `raw` or how to color/style the markers in the plot.
