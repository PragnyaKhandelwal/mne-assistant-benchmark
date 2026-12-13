When computing source-space power spectra using the `mne.minimum_norm.compute_source_psd_epochs` function with the dSPM method, the units on the y-axis should typically be in units of \(\mu V^2\). This is because the function computes the power spectral density (PSD), which is a measure of the power per unit frequency interval in the signal. In the context of electrophysiology, PSDs are often expressed in terms of microvolts squared (μV^2).

Here's a brief explanation of why \(\mu V^2\) is the appropriate unit:

1. **Power Density**: PSD represents the power per unit frequency interval, which is a standard concept in signal processing. The units of power are voltage squared (V^2), and since we are dealing with electrical signals, the voltage units used are microvolts (μV).

2. **Spectral Density**: The "density" part of the term "PSD" indicates that the power is distributed across different frequencies. Thus, the units are \(V^2 \times \text{Hz}^{-1}\). Given that the voltage units are microvolts, the units of PSD in this context become \(\mu V^2 \times \text{Hz}^{-1}\).

3. **Common Usage**: In neuroimaging and electrophysiology, PSDs are often reported in units of \(\mu V^2\). This is because it directly corresponds to the physical power in the signal, making it a straightforward and intuitive unit to report and interpret.

If you need to convert these units to other forms (e.g., dB/Hz), you can use standard methods for converting power spectral densities to decibels.
