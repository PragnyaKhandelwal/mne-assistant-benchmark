In MNE-Python, the annotated segments are indeed excluded automatically when computing covariance, epochs, or source estimates. Here's a breakdown of what happens:

1. **Covariance computation**: When you compute the covariance matrix using `info.cov()` or `info.cov_regularized()`, MNE-Python uses the `tmax` and `tmin` attributes of the `info` object to determine the time range to consider. By default, these attributes are set to the minimum and maximum of the `tmin` and `tmax` values for all channels in the `info` object. If you have annotated segments (bad segments, in your case) in the data, their corresponding timestamps are not included in the computation of `tmin` and `tmax`. As a result, the covariance matrix is computed only for the good segments.
2. **Epoch creation**: When you create epochs using `epochs.create(epochs.info, tmin, tmax, tfr, baseline, event_id)`, MNE-Python automatically excludes the annotated segments from the data. The `tmin` and `tmax` parameters specify the time range to consider, and the `baseline` parameter (if set) further refines the time range. Annotated segments within this time range are skipped, and only the good segments are used to create the epochs.
3. **Source estimation**: When you compute source estimates using functions like `mne.beamformer.lcmv()` or `mne.source_estimate.SourceEstimate()`, MNE-Python also uses the `info` object to determine the relevant time range. Annotated segments are excluded from the computation, just like in the case of covariance and epoch creation.

To verify that annotated segments are being excluded, you can:

* Check the `info` object after manual annotation to ensure that the bad segments' timestamps are not included in the `tmin` and `tmax` attributes.
* Inspect the data or epochs before and after applying the annotation to confirm that the bad segments have been removed.

In summary, MNE-Python automatically excludes annotated segments when computing covariance, epochs, or source estimates, so you don't need to explicitly remove them from the data.
