The short answer is that dSPM power has no physical unit, so the y-axis should be labeled as unitless or arbitrary.

**Why dSPM is unitless**

dSPM normalizes the minimum-norm estimate by its noise sensitivity, which cancels the physical units. A community answer on the Discourse forum says that the example uses dSPM, which has no unit.[1] The same answer notes that with MNE you would get nAm^2 / Hz, so the unit depends on the method you pass to `compute_source_psd_epochs`.[1] That reply comes from a forum discussion rather than the official docs, so treat it as a practical explanation.

**Suggested y-axis label**

Since the values are dimensionless, you can label the axis as something like `"dSPM power (a.u.)"`. Be consistent across conditions and subjects, because you can compare dSPM values relatively but not as absolute quantities. A log or dB scale is also common for spectra, as long as you apply it consistently.

```python
ax.set_ylabel("dSPM power (a.u.)")
```

**Related reading**

- The function's own docstring describes the method options (`"MNE"`, `"dSPM"`, `"sLORETA"`, `"eLORETA"`) and the multitaper approach: [compute_source_psd_epochs](https://github.com/mne-tools/mne-python/blob/main/mne/minimum_norm/time_frequency.py#L1163)
- There's a related discussion on the forum, see: [Understanding the unit and outputs of compute_source_psd_epochs()](https://mne.discourse.group/t/understanding-the-unit-and-outputs-of-compute-source-psd-epochs/4358)

**Follow-up options**

1. Do you want to use `method="MNE"` instead, so the y-axis carries physical units?
2. Are you comparing conditions or plotting a single subject's spectrum?
3. Would you like help extracting the PSD for a specific label or frequency band?
