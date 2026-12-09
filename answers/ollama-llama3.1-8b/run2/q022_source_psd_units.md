When using dSPM (dynamical Statistical Parametric Mapping) as the source localization method in MNE-Python, the power spectra computed with `mne.minimum_norm.compute_source_psd_epochs` represent the variance of the source activity in a particular frequency band.

The units of the y-axis are typically expressed in **dB** (decibels) of the **source variance**.

To be more specific:

- The x-axis represents the frequency (usually in Hz).
- The y-axis represents the source variance in decibels (dB). Each decibel is a 10-fold increase in power.

This is because dSPM estimates the variance of the source activity, which is then normalized by the average variance across the entire cortex. The resulting power spectra are expressed in decibels to provide a more interpretable and comparable representation of the variance across different frequency bands.

So, to answer your question, you should put "dB" or "dB of source variance" on the y-axis when interpreting your source-space power spectra computed with dSPM.
