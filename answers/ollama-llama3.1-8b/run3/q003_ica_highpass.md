Here's the code to fit ICA to your `raw` object using MNE-Python:

```python
from mne import filters
from mne.preprocessing import ICA

# Fit ICA with 10 components
ica = ICA(n_components=10)
ica.fit(raw)
```

In this code, we first import the necessary modules from MNE-Python. We then create an instance of the `ICA` class with the desired number of components (`n_components=10`). The `fit()` method is used to estimate the ICA components from the data. The estimated ICA object is then stored in the `ica` variable.

Note that this code assumes that you have already loaded your EEG data into an MNE-Python `raw` object, which is not shown in this snippet. If you need help with loading your data, let me know and I can provide more information.
