You can use the `mne.preprocessing.ICA` class to perform ICA on your EEG data. Here is the Python code to fit the ICA and store the fitted object in a variable called `ica`:

```python
from mne.preprocessing import ICA

# Assuming 'raw' is your MNE-Python raw object
ica = ICA(n_components=10, random_state=23)
ica.fit(raw)
```

In this code:

*   `n_components` is set to 10, which means ICA will extract 10 components from your EEG data. You can adjust this number based on your specific needs and the quality of the components.
*   `random_state` is set to 23 for reproducibility. You can change this to a different value or remove it to get different initializations.
*   `ica.fit(raw)` fits the ICA to your raw EEG data.

After running this code, `ica` will be a fitted ICA object that you can use for artifact removal, e.g., by calling `ica.apply(raw)` on your raw data.
