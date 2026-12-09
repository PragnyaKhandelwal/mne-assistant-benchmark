You can use the `mne.preprocessing` module to apply ICA to your EEG data. Here is an example code snippet that fits an ICA to your `raw` object and stores the fitted object in the variable `ica`:

```python
import mne

# Assuming 'raw' is your MNE-Python 'raw' object
ica = mne.preprocessing.ICA(n_components=10).fit(raw)
```

This code creates an instance of `mne.preprocessing.ICA` with `n_components=10` and then calls its `fit` method on your `raw` object. This will apply the ICA algorithm to the data and store the fitted object in `ica`. 

Note: You might want to also run `ica.apply(raw)` later to apply the ICA to the raw data and remove the eye blink artifacts. However, in this case, we are just fitting the ICA to the data, not applying it yet. 

Also, note that the number of components (10 in this example) is chosen as an example. You might need to use a different number of components depending on your dataset and the specific ICA algorithm used. 

The `fit` method will return the fitted ICA object, which can be used later to apply the ICA to other data or to remove artifacts from the data.
