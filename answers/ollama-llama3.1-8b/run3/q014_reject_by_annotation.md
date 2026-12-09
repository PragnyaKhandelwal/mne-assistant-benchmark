Here is the code that achieves what you described:

```python
import numpy as np

# assuming raw is your time series data with noisy spans marked
# and variances is an empty list

# select clean data
clean_raw = np.array([x for x in raw if not x.annotation.startswith('BAD_')])

# compute variance for each channel
variances = np.var(clean_raw, axis=0)
```

Here is a brief explanation of the code:

1. We first select the clean data by using a list comprehension to create a new numpy array `clean_raw` that only contains the elements from `raw` where the annotation does not start with `'BAD_'`.
2. We then compute the variance for each channel by using `np.var()` with `axis=0`, which computes the variance along the rows (i.e., for each channel).

Note that this assumes that `raw` is a numpy array or a similar structure that can be indexed and manipulated as a 1D or 2D array. If `raw` is a pandas Series or DataFrame, you may need to modify the code accordingly. 

Also note that this code assumes that the noisy spans are marked with annotations that start with `'BAD_'` and the clean spans have no such annotations. If your annotation system is different, you may need to adjust the code accordingly. 

Here is a more robust version of the code with some error checking:

```python
import numpy as np

# assuming raw is your time series data with noisy spans marked
# and variances is an empty list

# check if raw is a numpy array
if not isinstance(raw, np.ndarray):
    raise ValueError("raw must be a numpy array")

# select clean data
clean_raw = np.array([x for x in raw if not x.annotation.startswith('BAD_')])

# check if clean_raw is not empty
if clean_raw.size == 0:
    raise ValueError("no clean data found")

# compute variance for each channel
variances = np.var(clean_raw, axis=0)
```

This code adds some error checking to make sure that `raw` is a numpy array and that there is at least some clean data. If either of these conditions is not met, it raises a ValueError with a helpful message.
