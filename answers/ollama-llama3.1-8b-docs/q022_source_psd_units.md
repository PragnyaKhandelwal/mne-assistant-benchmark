According to the MNE-Python documentation, the `compute_source_psd_epochs` function computes the source power spectral density (PSD) for each epoch. The PSD is a measure of the power of a signal at different frequencies.

The units of the y-axis are the same as the units of the signal itself, which are typically measured in volts (V). Therefore, the units of the y-axis should be volts squared per hertz (V^2/Hz) or decibels (dB) if you specified `adaptive=True`.
