## Cause

The BioSemi Status channel isn't a pure trigger line. The lower 8 bits carry your trigger codes. The upper bits carry system status information (for example CMS/battery flags). A forum thread describes it this way: the BioSemi system uses the lower 8 bits for actual trigger codes and the upper 8 bits for status updates about the system.[1] Those status bits produce the large values and extra events. I took that wording from the forum search result, not from an official doc.

## Fix

`mne.find_events` has a `mask` argument. Use it to keep only the lower 8 bits:

```python
import mne

events = mne.find_events(
    raw,
    stim_channel='Status',
    mask=255,            # keep only the lower 8 bits (0b11111111)
    mask_type='and',     # bitwise AND with the mask
    shortest_event=1,    # BioSemi triggers can be very short
)

# Keep only your codes (1, 2, 3), in case stray values remain
events = events[(events[:, 2] >= 1) & (events[:, 2] <= 3)]
```

`mask` and `mask_type` are documented on `find_events`. The docstring snippet I retrieved cut off before the `mask` description, so I haven't checked it myself. `mask_type` should default to `'and'`.

## Check

```python
print(mne.count_events(events))   # should show only {1, 2, 3}
```

## Notes
- Triggers can last only 1 sample. Hence `shortest_event=1` (the default is 2).
- If you still see extra events, use `consecutive=False` or `min_duration`. These are documented parameters.

## Next steps
- Do you want to build `Epochs` with `event_id={'A':1,'B':2,'C':3}`?
- Is the event count still wrong after masking? I can help inspect the raw Status values with `np.unique`.
- Related forum thread: https://mne.discourse.group/t/ignore-wrong-triggers-from-data-collection/6560
