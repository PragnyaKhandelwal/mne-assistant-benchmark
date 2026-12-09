When computing source-space power spectra with `mne.minimum_norm.compute_source_psd_epochs` using dSPM, the units on the y-axis depend on the chosen forward model and the units of the source space.

dSPM is a weighted source estimate, where the weights are computed based on the forward model and the covariance of the noise. The power spectral density (PSD) is typically expressed in units of [V^2/Hz] (volts squared per Hertz).

However, when you use a dipole-based forward model (like the one used by MNE), the units of the source space are usually in units of [dSPM]. dSPM is a dimensionless quantity, but it can be thought of as a measure of the source amplitude relative to the noise level.

To get the correct units, you can use the `mne.minimum_norm.compute_source_psd_epochs` function with the `average=True` argument, which will return a PowerSpectrum object with the correct units.

Here's a code snippet to help you:
```python
from mne.minimum_norm import compute_source_psd_epochs

# assume 'epochs' is your MEG/EEG data, and 'src' is your source space

# Compute source-space power spectra
powspec = compute_source_psd_epochs(epochs, src, method='dSPM', average=True)

# Plot the power spectra (y-axis units will be [dSPM^2/Hz])
powspec.plot(window_size=1, fmin=1, fmax=100)
```
In this case, the y-axis units will be [dSPM^2/Hz], which is a measure of the power spectral density of the source space.
