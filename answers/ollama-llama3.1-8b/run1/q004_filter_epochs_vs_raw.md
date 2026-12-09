In MNE-Python, it's generally recommended to apply filtering to the raw data, not the epochs. Here's why:

1. **Filtering is an irreversible operation**: Once you filter your data, you can't go back to the original, unfiltered signal. If you filter your epochs, you'll lose the original, unfiltered signal.
2. **Filtering is typically applied at the source**: Filtering is often used to remove noise or artifacts from the raw data before computing the epochs. By filtering the raw data, you can ensure that the noise is removed before you extract epochs.
3. **Epochs already contain some filtering**: When you epoched your data, MNE-Python applied some filtering to the raw data by default (typically a notch filter). If you filter your epochs, you'll be double-filtering, which can lead to unpredictable results.

That being said, there are some cases where filtering epochs might be necessary (e.g., when you need to remove artifacts that are specific to certain conditions or time intervals). However, in general, it's better to filter the raw data.

Here's the code to filter your raw data:
```python
import mne

# Load your raw data
raw = mne.io.read_raw_eeg('your_data.eeg')

# Filter the raw data
raw.filter(l_freq=1, h_freq=40, method='fir')

# Save the filtered raw data (optional)
raw.save('filtered_data.eeg')
```
If you want to filter your epochs, you can do so using the `filter` method, but be aware of the potential pitfalls:
```python
epochs.filter(l_freq=1, h_freq=40, method='fir')
```
Keep in mind that if you choose to filter your epochs, make sure to save the filtered epochs separately from the unfiltered ones, in case you need to go back to the original data.

In summary, it's generally recommended to filter the raw data, not the epochs. If you have any specific reasons for filtering your epochs, make sure to carefully consider the potential implications.
