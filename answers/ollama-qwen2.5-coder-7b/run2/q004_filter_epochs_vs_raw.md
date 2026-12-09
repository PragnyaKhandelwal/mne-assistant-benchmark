Yes, you can filter your EEG data directly using the `filter` method in MNE-Python. This method applies a band-pass filter to the data. You can apply the filter directly to the epochs to ensure that the filtering is applied consistently across all epochs.

Here’s how you can apply a 1-40 Hz band-pass filter to your epochs:

```python
import mne

# Assuming epochs is your MNE Epochs object
# Filter the epochs
epochs_filtered = epochs.copy().filter(l_freq=1, h_freq=40, fir_design='firwin')

# Now epochs_filtered contains the data after applying the 1-40 Hz band-pass filter
```

### Explanation:
- **`filter(l_freq, h_freq, fir_design='firwin')`:** This method applies a band-pass filter to the data.
  - **`l_freq`**: The lower frequency (in Hz) of the band-pass filter. Here, it is set to 1 Hz.
  - **`h_freq`**: The upper frequency (in Hz) of the band-pass filter. Here, it is set to 40 Hz.
  - **`fir_design='firwin'`**: This parameter specifies the type of filter to use. `'firwin'` is a common choice for FIR (finite impulse response) filters, which are efficient and effective for filtering EEG data.

### Important Considerations:
1. **Filter Order**: The default order for FIR filters in MNE-Python is 10. If you need a higher order, you can specify it using the `filter_length` parameter.
   
   ```python
   epochs_filtered = epochs.copy().filter(l_freq=1, h_freq=40, fir_design='firwin', filter_length='auto')
   ```
   
   The `'auto'` option will choose an appropriate filter length based on the sampling frequency and the specified frequencies.

2. **Decimation**: If your data is sampled at a very high rate (e.g., 2000 Hz), filtering might introduce significant phase shifts. In such cases, you might consider decimating the data before filtering.

   ```python
   epochs_decim = epochs.copy().decimate(10)  # Decimate by a factor of 10 (i.e., reduce the sampling rate by a factor of 10)
   epochs_filtered = epochs_decim.filter(l_freq=1, h_freq=40, fir_design='firwin')
   ```

3. **Copy Data**: It's a good practice to copy the epochs before applying the filter to avoid modifying the original epochs object.

   ```python
   epochs_filtered = epochs.copy().filter(l_freq=1, h_freq=40, fir_design='firwin')
   ```

By following these steps, you can ensure that your EEG data is properly filtered, and the filtering is applied consistently across all epochs.
