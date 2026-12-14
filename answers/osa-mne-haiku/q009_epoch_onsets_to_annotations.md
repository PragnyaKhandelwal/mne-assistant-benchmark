You can convert each kept epoch's start sample into an annotation onset and append it to `raw`. `epochs.events` already holds only the surviving epochs, so dropped ones are excluded automatically.

```python
import mne

sfreq = raw.info['sfreq']
# Epoch start in raw sample coordinates (event sample + tmin offset)
start_samples = epochs.events[:, 0] + round(epochs.tmin * sfreq)
# Convert to seconds relative to the first sample of raw
onsets = (start_samples - raw.first_samp) / sfreq

new_annots = mne.Annotations(onset=onsets, duration=0, description='kept',
                             orig_time=raw.annotations.orig_time)
raw.set_annotations(raw.annotations + new_annots)  # modifies raw in place
raw.plot()
```

**Why this works**

- **Sample offset:** `epochs.events[:, 0]` is the event sample in the raw recording, so subtracting `raw.first_samp` puts it on the time axis that annotations use.
- **Epoch start, not event:** Adding `tmin` makes the marker sit where the epoch begins. If you want the marker at the event itself, drop that term.
- **Preserving existing annotations:** Concatenating with `raw.annotations` keeps any bad-segment annotations you already have. `set_annotations` replaces the whole set, so without the concatenation they would be lost.
- **Duration:** A duration of 0 gives point markers. Setting `duration=epochs.tmax - epochs.tmin` would show each epoch as a span.

**Follow-up options**

- Would you like to plot these markers over the raw data alongside your bad-segment annotations?
- Do you need to save the annotated raw file, or to use these onsets for a later step?
- Would it help to check how the onsets align with `raw.times` for a specific epoch?
