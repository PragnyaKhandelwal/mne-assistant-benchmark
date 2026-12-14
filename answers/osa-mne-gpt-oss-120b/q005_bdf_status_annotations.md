## Loading the BDF with the status channel as a stimulus

`mne.io.read_raw_bdf` automatically treats any channel named **“status”** or **“trigger”** (case‑insensitive) as a stimulus (STIM) channel — this is the default `stim_channel='auto'` behavior.[1][2]  
If your file uses a different name, pass it explicitly (e.g., `stim_channel='Status'`).

```python
import mne

# Load, ensuring the status channel is a stim channel
raw = mne.io.read_raw_bdf('subject.bdf', preload=True,
                         stim_channel='auto')   # or 'Status' if needed
print(raw.get_channel_types(['Status']))   # should show 'stim'
```

## Extracting events from the status channel

Once the channel is marked as `stim`, `mne.find_events` parses its integer codes into an event array:

```python
events = mne.find_events(raw, shortest_event=1)   # default settings
print(events[:5])                                 # first few events
```

If the triggers are stored as **annotations** (some BDF files embed them in the header), you can retrieve them via `raw.annotations` and convert them with `mne.events_from_annotations` [forum discussion on BDF triggers].

## Common pitfalls & fixes

* **Wrong channel type** – after loading, manually set it:  
  `raw.set_channel_types({'Status': 'stim'})`.
* **Multi‑bit codes** – the status channel may contain bit‑packed values; use `mne.find_events` with `min_duration`/`shortest_event` to separate them, or decode the bits yourself if needed.

---

**Next steps you might try**

1. Verify the channel type and inspect the raw values (`raw['Status'][:10]`).  
2. If events look mis‑aligned, adjust `min_duration` in `find_events`.  
3. For annotation‑based triggers, explore `raw.annotations` and `mne.events_from_annotations`.
