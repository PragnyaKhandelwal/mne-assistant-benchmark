According to the documentation, annotated segments are excluded when computing covariance, epochs, or source estimates. 

When creating the `Epochs` object, if `reject_by_annotation` is `True` (default), epochs overlapping with segments whose description begins with "bad" are rejected. This is stated in the `reject_by_annotation` parameter of the `Epochs` constructor.

Similarly, when estimating the noise covariance matrix using `compute_raw_covariance` or `compute_covariance`, if `reject_by_annotation` is `True` (default), epochs overlapping with segments whose description begins with "bad" are rejected.

However, it's worth noting that annotations are not removed from the data when computing source estimates. Instead, the source estimates are computed on the data after rejecting epochs based on annotations.

So, to answer your question, yes, annotated segments are excluded automatically when you compute covariance, epochs, or source estimates in MNE-Python, provided that `reject_by_annotation` is `True`.
