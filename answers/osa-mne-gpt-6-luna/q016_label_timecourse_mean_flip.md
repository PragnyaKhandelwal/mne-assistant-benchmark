## Use `mean` for magnitude dSPM

If your dSPM estimates come from a free- or loose-orientation inverse with `pick_ori=None`, they are non-negative magnitudes. `mean_flip` applies sign flips based on cortical normals, which is intended for **signed** source estimates; on magnitudes, that can cause cancellation and subject-dependent signs. Use `mode="mean"` instead.[1]

```python
label_tc = mne.extract_label_time_course(
    stc, labels, src, mode="mean"
)
```

This gives you an average **activation magnitude**, not a signed current time course. Don’t manually flip participants’ traces to make them agree.

## If polarity matters

Recompute signed source estimates—for example, using surface-normal orientation (`pick_ori="normal"`)—with a consistent orientation convention, then use `mean_flip` to account for differing vertex normals within each label. `mean_flip` is intended for signed estimates such as fixed-orientation or normal-orientation estimates.[1]

There’s a related discussion on the forum, see: [functional labels and source estimates](https://mne.discourse.group/t/functional-labels-and-stc-surface-source-estimates/670).

If you share how you computed the dSPM estimates (especially `pick_ori`), I can confirm which case applies. I can also suggest how to preserve polarity for your group analysis or check that your labels are aligned across participants.
