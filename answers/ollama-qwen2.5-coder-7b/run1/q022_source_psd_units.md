When computing source-space power spectra with `mne.minimum_norm.compute_source_psd_epochs` using the DSPM (Direct Source Power Mapping) method, the units of the y-axis typically represent the power spectral density (PSD).

The power spectral density is usually measured in:

\[ \text{Units} = \frac{\text{Power}}{\text{Frequency}} \]

For the specific case of source-space PSD in MNE-Python, if the data is in voltage (V) and the time is in seconds, the PSD units can be:

\[ \text{Units} = \text{V}^2/\text{Hz} \]

This is because the power is the square of the voltage, and the frequency is in Hertz (Hz).

If your data is in microvolts (μV), then the PSD units would be:

\[ \text{Units} = \text{μV}^2/\text{Hz} \]

It's important to ensure that the units are consistent with the units of your input data. MNE-Python provides a clear and detailed documentation that helps in understanding the units for different types of analyses, including source-space PSD.
