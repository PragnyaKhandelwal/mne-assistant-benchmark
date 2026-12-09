Here's how you can do it:

```python
import numpy as np

# Assuming raw and variances are already defined
# and raw is an array of shape (n_time_samples, n_channels)

# Filter out the noisy spans
clean_raw = raw[np.all([annotation['description'].startswith('BAD_') == False for annotation in raw.annotations], axis=0)]

# Compute the variance of each channel
variances = np.var(clean_raw, axis=0)
```

This code first filters out the noisy spans by creating a boolean mask where each channel's value is `True` if the corresponding annotation's description does not start with 'BAD_'. It then uses this mask to select only the clean data from the `raw` array. Finally, it computes the variance of each channel by taking the variance along the first axis (i.e., `axis=0`) of the clean data.

Note that this assumes that `raw` is a NumPy array with shape `(n_time_samples, n_channels)` and `annotations` is a list of annotations where each annotation is a dictionary with a `'description'` key. If this is not the case, you may need to modify the code accordingly.
