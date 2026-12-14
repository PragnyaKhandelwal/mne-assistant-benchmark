The large values usually come from the upper bits of the BioSemi status word. Masking out those bits leaves only your trigger codes.

## Why this happens

BioSemi packs more into the Status channel than your trigger codes. On the forum, one answer explains that the lower 8 bits carry the actual trigger codes, while the upper 8 bits hold status information about the system, and that this is what generates the unusually high event codes.[1][1] Each change in those upper bits can register as an extra event.

## Fix: mask the lower 8 bits

```python
import mne

events = mne.find_events(raw, stim_channel='Status', mask=255, mask_type='and')
print(mne.unique(events[:, 2]))  # should show only 1, 2, 3
```

`mask` is the value of the digital mask to apply to the stim channel values.[2] `mask_type='and'` is the default and keeps the bits that the mask selects (the lower 8 bits here).

## Checks

- If the printed codes are still not just 1, 2 and 3, inspect the raw values with `mne.find_events(raw, stim_channel='Status', mask=255, consecutive=False)` and look for glitches.
- If your triggers are sent back-to-back without the value returning to zero, you may need `consecutive=True`. The docs say that with it, find_events returns samples at which the event changes, regardless of whether it first returns to zero.[2]
- Watch for very short glitches: `shortest_event` defaults to 2 samples, and shorter changes can raise an error.

There's a related discussion on the forum, see: https://mne.discourse.group/t/ignore-wrong-triggers-from-data-collection/6560

## Follow-up options

1. Want me to check why `find_events` raises an error on your glitches, or how to tune `shortest_event`?
2. Would you like help building epochs from `events` with `mne.Epochs`?
3. Do you want to see how to map the codes to event names with an `event_id` dictionary?
