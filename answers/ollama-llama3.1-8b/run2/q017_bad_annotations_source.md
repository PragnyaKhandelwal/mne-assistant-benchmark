A nice question about MNE-Python!

Yes, the annotated segments are automatically excluded when computing covariance, epochs, or source estimates in MNE-Python.

Here's what happens under the hood:

1. **Covariance computation**: When computing covariance using `mne.compute_covariance()`, MNE-Python uses the `epochs` parameter, which is a `mne.Epochs` object. If you have annotated segments, they are already excluded from the `epochs` object, so they won't be included in the covariance computation.
2. **Epochs creation**: When creating epochs using `mne.Epochs()`, MNE-Python uses the `tmin` and `tmax` parameters to define the time window of interest. If you have annotated segments, they are excluded from the `epochs` object, so they won't be included in the epoch creation process.
3. **Source estimates**: When computing source estimates using `mne.source_estimate()`, MNE-Python uses the `epochs` object, which (as mentioned earlier) has already excluded the annotated segments.

To confirm this, you can:

* Check the `epochs` object after manual annotation: `print(epochs.events)` should show the events corresponding to the annotated segments excluded.
* Verify that the annotated segments are not included in the covariance or source estimates computations: use the `verbose` parameter to inspect the intermediate results, e.g., `mne.compute_covariance(epochs, verbose='debug')`.

So, to summarize: yes, MNE-Python automatically excludes annotated segments when computing covariance, epochs, or source estimates.
