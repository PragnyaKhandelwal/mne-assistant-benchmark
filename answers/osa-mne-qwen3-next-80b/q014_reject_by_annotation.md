To compute the variance of each channel from only the clean (non-BAD) segments, you can use `raw.get_data()` with `exclude` to ignore annotated bad segments, then compute variance along the time axis.

```python
# Get data excluding annotated bad segments
clean_data = raw.get_data(exclude=[annot.description for annot in raw.annotations if annot.description.startswith('BAD_')])
variances = clean_data.var(axis=1)  # Shape: (n_channels,)
```

This excludes all annotations starting with `'BAD_'` and computes variance per channel across remaining time points.

For more details on annotation-based data exclusion, see: [Annotating continuous data](https://mne.tools/stable/auto_tutorials/raw/30_annotate_raw.html). 

Would you like help validating the annotation labels or plotting the resulting variances?
