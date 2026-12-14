**Disable baseline correction when creating the epochs**

`Epochs` applies a default baseline of `(None, 0)` (from the start of each epoch up to time 0) which removes the DC offset.[1] To keep the raw, un‑corrected signal, pass `baseline=None` at construction:

```python
# Re‑create epochs without baseline correction
epochs = mne.Epochs(raw, events,
                    tmin=-0.2, tmax=0.5,
                    baseline=None,   # <-- no baseline removal
                    preload=True)    # optional but speeds up get_data()
data = epochs.get_data()          # NumPy array of shape (n_epochs, n_channels, n_times)
```

**Why you can’t “undo” it later**  
Baseline correction is performed in‑place on the epoch data and cannot be reverted once applied.[1] If you already have an `Epochs` object with baseline applied, you’ll need to re‑epoch from the original `Raw` (or reload the raw file) with `baseline=None`.

**Quick checklist**

- Use `baseline=None` when calling `mne.Epochs`.
- Set `preload=True` if you plan to access the data repeatedly.
- Store the result in `data` as shown above.

**Next steps you might try**

1. Verify the DC offset is preserved by plotting a single epoch (`epochs.plot()`).
2. If you need to apply a custom baseline later, call `epochs.apply_baseline((a, b))` with your own interval.
3. Explore saving the raw‑epoch array (`np.save('epochs.npy', data)`) for downstream analyses.
