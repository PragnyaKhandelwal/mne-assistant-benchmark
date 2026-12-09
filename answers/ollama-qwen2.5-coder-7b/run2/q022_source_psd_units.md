When computing source-space power spectra using `mne.minimum_norm.compute_source_psd_epochs` with the dSPM method, the units for the y-axis depend on the units of your original data and the method used for normalization.

Here’s a step-by-step explanation to determine the units for the y-axis:

1. **Original Data Units**: If your original data (e.g., EEG, MEG) is in microvolts (μV) and your power spectra are computed over epochs, the power is typically in voltage squared (V²).

2. **Frequency Units**: The x-axis of your power spectrum plot will represent frequency in Hertz (Hz).

3. **Normalization**: The dSPM method normalizes the source estimates by a data-dependent weighting scheme. The normalization factor for dSPM is the square root of the sum of squared data values (i.e., the L2 norm of the data).

4. **Power Spectral Density (PSD) Units**: The power spectral density is the power per unit frequency. For dSPM, the power per unit frequency (PSD) will be in units of V²/Hz.

Therefore, the units for the y-axis should be **V²/Hz**.

Here’s an example of how you might plot the power spectra in Python using `mne`:

```python
import mne

# Assuming 'epochs' is your MNE Epochs object and 'inverse_operator' is your inverse operator
source_power, stc = mne.minimum_norm.compute_source_psd_epochs(epochs, inverse_operator, sfreq=None, reg=None, lambda2=1.0, method='dSPM', pick_types='eeg', baseline=None, n_cycles='auto', n_fft=None, verbose=None)

# Plot the source power spectra
source_power.plot()
```

In this plot, the y-axis will represent the power in **V²/Hz**.
