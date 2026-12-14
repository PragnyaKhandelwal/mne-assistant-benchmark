## Extract the BioSemi trigger codes

BioSemi’s `Status` channel can contain non-trigger status bits alongside your event code. Mask to the lower 8 bits, then keep only the codes your experiment used:

```python
import numpy as np

events = mne.find_events(
    raw,
    stim_channel="Status",
    mask=0xFF,
    mask_type="and",
    consecutive=True,
)
events = events[np.isin(events[:, 2], [1, 2, 3])]
```

`mask` applies a digital mask to the stim-channel values, and `events` is returned as an `(n_events, 3)` array.[1] `consecutive=True` also detects a change directly from one nonzero trigger code to another; the final line excludes any remaining codes outside 1–3.

There’s a related discussion on the forum, see: [BioSemi trigger values](https://mne.discourse.group/t/ignore-wrong-triggers-from-data-collection/6560).

- Check the extracted IDs with `np.unique(events[:, 2], return_counts=True)`.
- If events are still missing, inspect the `Status` channel around a trigger to confirm its pulse duration and values.
