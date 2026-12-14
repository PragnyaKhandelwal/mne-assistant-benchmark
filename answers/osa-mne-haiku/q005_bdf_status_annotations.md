## Parsing the BDF status channel

**1. Load the file so the status channel is marked as STIM.** With the default `stim_channel='auto'`, channels named 'status' or 'trigger' (case insensitive) are set to STIM.[1] You can also name the channel explicitly.

**2. Mask the lower 8 bits when finding events.** On Biosemi systems, the status channel packs two kinds of data into one 24-bit value. According to a forum answer, the lower 8 bits carry the trigger codes, and the upper 8 bits carry status updates about the system.[2] Those upper bits produce the unexpected high codes (such as 202020) that you may see. The `mask` argument of `find_events` handles this: it sets the value of the digital mask applied to the stim channel values, and if None, no masking is performed.[3]

```python
import mne

raw = mne.io.read_raw_bdf(fname, stim_channel='Status', preload=True)
events = mne.find_events(raw, stim_channel='Status', mask=255)
```

**3. Check the event timing parameters.** `find_events` defaults to shortest_event: Minimum number of samples an event must last (default is 2).[3] If the duration is less than this an exception will be raised. If you get exceptions on very brief triggers, look at this setting. Also, mask_type defaults to `'and'`, which matches MNE-C masking behavior.[3]

## Caveats

- If you downsample, recompute events afterward. The docstring warns that events computed before decimation are no longer valid.[3]
- I couldn't verify the exact status-bit layout for every BDF variant. Check your acquisition system's documentation.

## Follow-ups

- Do you want to see how to inspect the unique values in the status channel to confirm the bit layout in your data?
- Would it help to compare `find_events` with reading annotations from the BDF file instead?
