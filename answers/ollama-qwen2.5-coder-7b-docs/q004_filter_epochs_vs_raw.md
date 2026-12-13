Yes, you should filter the epochs directly. The `filter` method in MNE-Python is designed to be used on epochs or raw data to apply a specified band-pass, low-pass, or high-pass filter. Since your data is already epoched, using the `filter` method on the epochs object will apply the filter to each epoch independently, preserving the epochs structure and making it easier to analyze the filtered data.

Here's how you can apply a 1-40 Hz band-pass filter to your epochs:

```python
import mne

# Assuming 'epochs' is your MNE Epochs object
epochs.filter(l_freq=1, h_freq=40, fir_design='firwin')

# The epochs object now contains the filtered data
```

In this code snippet:
- `l_freq=1` specifies the lower cutoff frequency of the band-pass filter.
- `h_freq=40` specifies the upper cutoff frequency.
- `fir_design='firwin'` specifies the design method to use for the FIR filter. This method is generally recommended for good frequency response and efficient computation.

After applying the filter, the `epochs` object will contain the filtered data, and you can proceed with your analysis as usual.
