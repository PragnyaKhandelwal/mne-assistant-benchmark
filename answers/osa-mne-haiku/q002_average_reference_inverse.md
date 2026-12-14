## Re-referencing to the average

Use `set_eeg_reference` with `'average'`. It modifies `raw` in place:

```python
# Option A: apply the average reference to the data now
raw.set_eeg_reference('average', projection=False)

# Option B (recommended before dSPM): add it as a projector
raw.set_eeg_reference('average', projection=True)
```

## Why use a projector for source localization

The `projection` argument specifies if the average reference should be computed as a projection (True) or not (False; default).[1] The inverse-modeling docs recommend the projector route. A forum thread reports that the average reference as a projector is recommended for inverse modeling in the documentation but is in fact mandatory. One user answer suggests that you can work with an applied average reference projection until you hit the inverse modeling steps, and then you may be able to simply add the average reference as a projector again. I could not verify the exact check MNE performs, so treat this as community guidance.

With Option B, the projector stays in `raw.info['projs']` and is applied when you create `Epochs` (`proj=True` is the default). You can also call `raw.apply_proj()` if you want the data re-referenced immediately.

## Notes

- Make sure your EEG channels have a montage/electrode positions set, since the forward model needs them.
- Bad channels should be excluded from the average, and the `exclude` argument of `set_eeg_reference` handles this.

If you tell me your reference channel setup or whether you're using epochs, I can suggest the next steps.

**Follow-up options:**
1. How to set a montage and build the forward model (BEM/source space) for dSPM?
2. How to check whether the average-reference projector is active before computing the inverse?
3. Should I use CSD (current source density) instead of average reference?
