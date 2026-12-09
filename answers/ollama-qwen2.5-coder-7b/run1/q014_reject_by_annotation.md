To compute the variance of each channel from the clean data, you can follow these steps:

1. Identify and remove the noisy spans from the raw data.
2. Compute the variance for each channel from the cleaned data.

Here's a Python code snippet that demonstrates how to achieve this:

```python
import numpy as np

# Assuming raw is a 3D NumPy array with shape (n_samples, n_channels, n_samples_per_channel)
# and annotations is a 2D NumPy array with shape (n_samples, n_annotations)

# Identify noisy spans
noisy_spans = annotations[:, :].str.startswith('BAD_')

# Remove noisy spans
cleaned_data = np.zeros_like(raw)
for i, is_noisy in enumerate(noisy_spans):
    if not is_noisy:
        cleaned_data[i] = raw[i]

# Compute variance for each channel
variances = np.var(cleaned_data, axis=(0, 2))

print(variances)
```

This code snippet assumes that `raw` is a 3D NumPy array where each sample has multiple channels and time points. The `annotations` array contains the annotations indicating the noisy spans.

1. `noisy_spans` is a boolean array indicating whether each sample is noisy.
2. `cleaned_data` is a copy of `raw`, but with the noisy samples removed.
3. `variances` is computed for each channel using the `np.var` function, averaging across the samples and time points.

Make sure to adjust the code to match the actual structure and data types of your `raw` and `annotations` arrays.
