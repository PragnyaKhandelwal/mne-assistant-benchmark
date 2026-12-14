```python
import numpy as np

clean_data = raw.get_data(reject_by_annotation="omit")
variances = np.var(clean_data, axis=1)
```

`reject_by_annotation="omit"` excludes samples from annotations whose descriptions start with `bad`, including `BAD_` spans.[1] `variances` is a NumPy array with one variance per channel.

I can also show how to exclude channels marked bad, use sample variance (`ddof=1`), or compute variance for selected channel types.
