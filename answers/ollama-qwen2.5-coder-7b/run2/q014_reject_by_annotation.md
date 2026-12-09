To compute the variance of each channel from the clean data, you'll need to first identify and remove the noisy spans marked with annotations starting with 'BAD_'. Once you have the clean data, you can compute the variance of each channel. Below is an example of how you can do this using NumPy:

```python
import numpy as np

# Assuming `raw` is your raw data and annotations are stored in `annotations`
# Example:
# raw = np.array([[1.0, 2.0, 3.0, 4.0],
#                 [5.0, 6.0, 7.0, 8.0],
#                 [9.0, 10.0, 11.0, 12.0]])
# annotations = ['BAD_0', '0', '0', '0']

# Function to check if an annotation starts with 'BAD_'
def is_bad_annotation(annotation):
    return annotation.startswith('BAD_')

# Identify the bad spans
bad_spans = [i for i, annotation in enumerate(annotations) if is_bad_annotation(annotation)]

# Create a clean dataset by removing the bad spans
clean_data = np.delete(raw, bad_spans, axis=1)

# Compute the variance of each channel from the clean data
variances = np.var(clean_data, axis=0)

print(variances)
```

### Explanation:
1. **Identify Bad Spans**: The `is_bad_annotation` function checks if an annotation starts with 'BAD_'. The list comprehension `bad_spans` identifies the indices of the bad spans.
2. **Create Clean Dataset**: Using `np.delete`, we remove the bad spans from the `raw` data, resulting in `clean_data`.
3. **Compute Variance**: The `np.var` function computes the variance of each channel from the clean data along axis 0 (i.e., across the rows).

Make sure that `raw` and `annotations` are defined correctly in your code. This script assumes that `raw` is a 2D NumPy array and `annotations` is a list of strings corresponding to the annotations.
