This issue arises because dSPM source estimates can have arbitrary sign flips across participants due to the inverse solution's inherent ambiguity. To align signs across subjects for group analysis:

Use `mne.compute_source_morph()` to morph individual source estimates to a common template (e.g., `fsaverage`), then apply a **sign correction** based on the peak amplitude in a reference time window or a known polarity pattern (e.g., N100 in auditory cortex). Alternatively, compute the **mean-flip time course** per subject and then use the **sign of the group mean** to flip individual subjects’ time courses.

Here’s a focused fix:

```python
# After extracting time courses
tc = mne.extract_label_time_course(stc, labels, src, mode="mean_flip")
sign = np.sign(np.mean(tc[:, peak_window]))  # Determine dominant sign
tc *= sign  # Align all subjects to group polarity
```

This ensures consistent polarity across participants before averaging.

For more robust alignment, consider morphing to fsaverage first, then applying sign correction in source space before extracting label time courses.

Would you like help implementing the morphing step or identifying a reliable peak window for sign determination?
