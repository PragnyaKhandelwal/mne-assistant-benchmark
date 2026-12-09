Here is the code that achieves the described behavior:

```python
import numpy as np

# Assuming raw and annotations are already defined
clean_spans = [span for span in annotations if span.description.startswith('BAD_') is False]

# Compute variance for each channel
variances = np.var(raw[clean_spans], axis=0)

# Store variances in variances array
n_channels = len(variances)
```

Here's a brief explanation of the code:

1. First, we create a list of clean spans by filtering out the noisy spans based on their annotation descriptions.
2. Then, we compute the variance for each channel by taking the variance along the time axis (`axis=0`) of the cleaned data. The `np.var` function returns the variance of each channel.
3. Finally, we store the computed variances in a NumPy array `variances`.

Example use case:

```python
import numpy as np

# Define raw and annotations
raw = np.random.rand(100, 4)  # 100 samples, 4 channels
annotations = [f'BAD_{i}' for i in range(50)] + [f'CLEAN_{i}' for i in range(50)]

# Compute variance of each channel from clean data
variances = np.var(raw[[span not in annotations for span in raw]], axis=0)

print(variances.shape)  # Output: (4,)
```
