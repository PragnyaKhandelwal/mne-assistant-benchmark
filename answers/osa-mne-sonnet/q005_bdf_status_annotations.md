## Parsing the BDF status channel

`read_raw_bdf` defaults to `stim_channel='auto'`, which sets channels named `'status'` or `'trigger'` (case insensitive) to STIM.[1] You can then extract events with `mne.find_events`.

```python
import mne

raw = mne.io.read_raw_bdf("data.bdf", preload=True)  # stim_channel='auto'
events = mne.find_events(
    raw,
    stim_channel="Status",
    shortest_event=1,   # BioSemi triggers can be 1 sample long
    mask=255,           # keep only the low 8 trigger bits
    mask_type="and",
)
```

## Why masking matters

BioSemi's status channel is 24-bit. Besides your trigger bits, it carries system flags in the upper bits, such as CMS in range and battery status. This is from my general knowledge of the BioSemi format, not from the search results. Without a mask, those flags can offset your trigger values or create spurious events. Pick `mask` to match how many bits your trigger box sends. Use `255` for 8 bits or `2**16 - 1` for 16 bits.

`mask` is the digital mask applied to the stim channel values, and `mask_type='and'` is the default and matches MNE-C masking behavior.[2]

## Other common pitfalls

- **Short pulses:** `shortest_event` defaults to 2 samples, and an exception is raised if an event is shorter.[2] Set it to `1` for very brief triggers.
- **Overlapping codes:** `consecutive` controls whether a value change without a return to zero counts as a new event.[2]
- **Resampling:** Events computed before decimation are no longer valid, so recompute them after resampling.[2] A related forum thread reports a stim channel that was "messed up" after downsampling a BDF file: [downsampling in bdf file](https://mne.discourse.group/t/downsampling-in-bdf-file/900). Find events before you resample, or use the `exclude`/stim handling carefully.

## Related discussions

- [BioSemi Trigger IDs in MNE](https://mne.discourse.group/t/biosemi-trigger-ids-in-mne/1559)
- [How can I extract labels from the raw .bdf file?](https://mne.discourse.group/t/how-can-i-extract-labels-from-the-raw-bdf-file-deap-dataset/2704)

## Next steps

- Are your trigger values off, for example by 65280 or 128? I can help work out the right mask.
- Do you want to map event codes to names with `event_id` and build epochs?
- Do you want to convert events to annotations, or check the stim channel with `mne.find_events(..., output="step")`?
