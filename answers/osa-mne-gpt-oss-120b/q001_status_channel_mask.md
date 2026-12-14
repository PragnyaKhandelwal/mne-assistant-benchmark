## Extracting clean events from a BioSemi *Status* channel  

MNE’s `find_events` can mask out the high‑order bits that BioSemi stores in the 24‑bit trigger channel and can be told to only keep transitions from 0 → non‑zero.[1]  

```python
import mne

# Keep only the lower 8 bits (values 0‑255) and capture only
# the onset of each trigger (ignore intermediate changes)
events = mne.find_events(raw,
                         stim_channel='Status',   # explicit channel name
                         output='onset',
                         consecutive=False,      # 0→code only
                         mask=0xFF)               # mask out high bits
```

`events` is now an `(n_events, 3)` array with the sample index, previous value (0) and the trigger code (1, 2, 3). You can quickly check the extracted codes:

```python
import numpy as np
print(np.unique(events[:, 2]))
```

## Why this works  

- `stim_channel='Status'` forces MNE to look at the correct channel.[1]  
- `mask=0xFF` discards the extra bits that cause the “large values”.[1]  
- `consecutive=False` ensures you only get a single event when the trigger goes from 0 to a code, avoiding spurious extra events.[1]

## Next steps you might try  

1. **Create epochs** from these events with `mne.Epochs`.  
2. **Map event IDs** to descriptive names using an `event_id` dict.  
3. **Inspect timing** after down‑sampling (re‑compute events if you resample).
