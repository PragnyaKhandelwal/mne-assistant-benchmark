## Recommended setup

Use the **`fsaverage_1005`** montage if your cap follows standard 10–5 locations. MNE’s `fsaverage*` montages are already in fsaverage MRI coordinates, unlike generic spherical montages such as `standard_1005`.[1]

```python
montage = mne.channels.make_standard_montage("fsaverage_1005")
raw.set_montage(montage)

mne.viz.plot_alignment(
    raw.info, trans="fsaverage", subject="fsaverage",
    subjects_dir=subjects_dir, eeg="original", dig=True
)
```

For the forward solution, also use `trans="fsaverage"`; MNE provides this built-in template transform, so don’t substitute an identity transform or an arbitrary translation/rotation.[2] Use `subject="fsaverage"` and its matching source space and BEM. A template montage is still an approximation of each participant’s actual electrode positions; if you have digitized electrode locations, coregister those to the template scalp instead.

There’s a related discussion on the forum, see: [Misaligned sensor locations (EEG) when plotting sensors on fsaverage](https://mne.discourse.group/t/misaligned-sensor-locations-eeg-when-plotting-sensors-on-fsaverage/8670)

If you share your current montage name and `plot_alignment` call, I can help spot the mismatch. Or I can show the corresponding `make_forward_solution` call.
