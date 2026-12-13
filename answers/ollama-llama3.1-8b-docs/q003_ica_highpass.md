Here's how you can do it:

```python
from mne import io
from mne.preprocessing import ICA

# Load your raw EEG data
raw = io.read_raw_eeg('your_file.eeg')

# Fit ICA to the data
ica = ICA(n_components=10)
ica.fit(raw)
```

This will fit 10 ICA components to the data in your `raw` object and store the fitted object in the `ica` variable.
