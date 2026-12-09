When you compute source-space power spectra using MNE-Python's `mne.minimum_norm.compute_source_psd_epochs` function with the dynamic source prior (dSPM) approach, the units of the y-axis in the power spectra depend on the units of the data you provided to the function.

Here's a brief overview:

1. **Input Data Units**: If the data you provided to the function is in voltage (V), then the power spectra will be in micro-Volts squared (µV²).

2. **Frequency Units**: The x-axis of the power spectrum will typically be in Hertz (Hz).

3. **Units for the Power Spectra**: Therefore, the y-axis units will be µV²/Hz, which represents the spectral power per unit frequency.

Here's an example of how to compute and plot the power spectra using MNE-Python:

```python
import mne
from mne.minimum_norm import compute_source_psd_epochs

# Load your epochs data
epochs = mne.read_epochs('your_epochs_file.fif')

# Compute source-space power spectra with dSPM
source_psd, source_freqs = compute_source_psd_epochs(epochs, method='dSPM', tmin=0.0, tmax=None, fmin=0.5, fmax=40.0, n_fft=None, n_overlap=0, n_per_seg=None, n_jobs=1, pick_ori=None)

# Plot the power spectra
source_psd.plot(title='Source-space power spectra (dSPM)', show=True)
```

In this example, the y-axis of the plot will show the spectral power in units of µV²/Hz.
