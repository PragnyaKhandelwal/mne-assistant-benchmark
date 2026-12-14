**Why this happens**

`mean_flip` only makes sense for signed estimates. Per the docs, the sign flip assumes signed source estimates, such as those from a fixed orientation inverse or `pick_ori="normal"`.[1] Your dSPM estimates are probably from a free or loose orientation inverse with `pick_ori=None`, which yields non-negative values. For those, the flipped vertices partly cancel the others, so the sign of the result can differ between subjects.[1] A forum thread with the same symptom reaches the same conclusion: if your original STC is all positive, `mean_flip` should not be used.[1] `mean` is a more correct choice.

**What to do**

1. **Keep the current free-orientation dSPM (most likely case):** switch to `mode="mean"`. It ignores orientation of sources for standard source estimates, so there is no sign flip to go wrong.[1]

```python
label_tc = mne.extract_label_time_course(stc, labels, src, mode="mean")
```

2. **If you want signed, orientation-aware time courses:** compute the inverse with `pick_ori="normal"` in `apply_inverse`, then keep `mode="mean_flip"`. Those signed values are what the flip is designed for.

**Group averaging**

Whichever mode you choose, check that all subjects' labels are in the same space (e.g., morph to `fsaverage` with `mne.compute_source_morph`) before averaging, and check that the sign pattern is consistent across participants.

**Follow-up questions**

- Did you compute the inverse with `pick_ori=None`, `"normal"`, or a loose orientation? That determines which mode is right.
- Do you need signed (directional) time courses, or is label-level activity magnitude enough for your analysis?
- Would you like help setting up the morphing step for group averaging?
