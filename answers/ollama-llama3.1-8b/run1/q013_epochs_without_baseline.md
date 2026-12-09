You can store the original data, including the DC offset, in a separate variable before applying the baseline correction to the `epochs` object. Here's an example:
```python
import mne

# ... (rest of your code)

# Store the original data in 'data'
data = epochs.get_data()

# Apply baseline correction to epochs (this will remove the DC offset)
epochs.apply_baseline(lfreq=-0.2, hfreq=0.5)

# Now you can use 'data' as needed, and epochs will still have the baseline
# correction applied
```
Alternatively, you can use the `preload` parameter when creating the `Epochs` object to load the raw data into memory, which will preserve the DC offset:
```python
epochs = mne.Epochs(raw, events, tmin=-0.2, tmax=0.5, preload=True)
```
In this case, you won't need to store the original data in a separate variable.
