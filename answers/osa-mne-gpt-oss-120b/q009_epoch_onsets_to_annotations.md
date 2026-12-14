## Adding “kept” annotations to the original `Raw`

1. **Compute the start times of the kept epochs**  
   Each epoch’s onset in the continuous recording is the event sample divided by the sampling frequency, plus the epoch’s `tmin` offset.

2. **Append point‑annotations to `raw.annotations`**  
   `Annotations.append` adds entries in‑place — no need to create a new `Raw` object.[1]

```python
import numpy as np

# epochs: the cleaned Epochs object
# raw: the original Raw object (already loaded)

sfreq = raw.info['sfreq']                # sampling frequency (Hz)
onsets = epochs.events[:, 0] / sfreq + epochs.tmin   # seconds from start of raw

# Zero‑duration point annotations (visible as vertical lines in raw.plot)
raw.annotations.append(onsets, np.zeros_like(onsets), 'kept')
```

* `onsets` is a 1‑D array of start times (seconds).  
* `duration` is set to zero so the annotation appears as a line; you can use a tiny value (e.g., `0.001`) if you prefer a thin span.  
* Existing annotations are preserved because `append` works in‑place.[1]

Now `raw.plot()` will show a colored line (or short span) at every kept epoch start, letting you visually verify which segments survived cleaning.

---

### Next steps you might try
1. **Color‑code the annotations** – pass a `description` like `'kept_good'` and set a custom color via `raw.plot(color=dict(kept_good='g'))`.  
2. **Export the annotated raw** – `raw.save('raw_with_kept-annot.fif', overwrite=True)` to keep the markers for later sessions.  
3. **Combine with bad‑segment annotations** – use `raw.annotations.append(..., description='bad')` for rejected epochs and then filter with `reject_by_annotation=True` when re‑loading.
