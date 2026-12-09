In MNE-Python, it's generally recommended to apply filters to the raw data before epoching, rather than filtering the epochs directly. Here's why:

1. **Filtering reduces the amount of information**: When you filter the epochs, you're effectively reducing the amount of data. This can lead to a loss of information, especially if you're filtering out frequencies that contain valuable signal information.
2. **Filtering can be non-orthogonal**: Filtering can be a non-orthogonal operation, meaning that it can introduce artifacts and distortions in the data. When you filter the epochs, you're applying the filter multiple times, which can amplify these artifacts.
3. **Filtering is more efficient on raw data**: Filtering the raw data is generally more efficient than filtering the epochs. This is because the raw data has already been concatenated, so filtering can be applied in a single pass.

That being said, if you've already epoched your data, you can still filter the epochs. However, you should be aware of the potential consequences mentioned above.

Here's the code for filtering the raw data before epoching:
```python
import mne

# Load raw data
raw = mne.io.read_raw('your_data.raw.fif')

# Filter raw data
raw.filter(1, 40, method='fir', l_trans_bandwidth='auto', h_trans_bandwidth='auto')

# Epocha the data
epochs = raw.copy().crop(-0.2, 0.5).epoch()
```
And here's the code for filtering the epochs directly:
```python
import mne

# Load epochs
epochs = mne.read_epochs('your_data-epo.fif')

# Filter epochs
epochs.filter(1, 40, method='fir', l_trans_bandwidth='auto', h_trans_bandwidth='auto')
```
Note that in both cases, I've used the `fir` method, which is a finite impulse response filter. This is a good choice for band-pass filtering, as it allows for a smooth transition between the passband and stopband.

In summary, if you have the option, it's generally better to filter the raw data before epoching. However, if you've already epoched your data, you can still filter the epochs, but be aware of the potential consequences.
