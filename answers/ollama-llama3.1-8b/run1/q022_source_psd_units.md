When computing source power spectral densities (PSDs) with `mne.minimum_norm.compute_source_psd_epochs` using dSPM, the units on the y-axis are typically in units of `V^2/cm^3/Hz` (or `V^2/m^3/Hz` in SI units, depending on your channel type).

Here's a brief explanation:

1. dSPM (dynamic Statistical Parametric Mapping) is a source localization method that estimates the source activity in a 3D volume. The method is based on a linear inverse solution, which estimates the neural activity in the brain.
2. The `compute_source_psd_epochs` function computes the PSD of the estimated source activity for each epoch. The PSD is a measure of the power (or variance) of the signal at each frequency.
3. The units of the PSD are the square of the unit of the source activity, which is typically measured in Volts (V). Since we're dealing with source activity in a 3D volume, we need to consider the volume of the source. The `V^2/cm^3` (or `V^2/m^3`) units reflect the power per unit volume.

To give you a better idea, here are some approximate values for different frequency bands:

* Delta band (0.5-4 Hz): ~10^-10 V^2/cm^3
* Theta band (4-8 Hz): ~10^-9 V^2/cm^3
* Alpha band (8-12 Hz): ~10^-8 V^2/cm^3
* Beta band (13-30 Hz): ~10^-7 V^2/cm^3
* Gamma band (30-100 Hz): ~10^-6 V^2/cm^3

Keep in mind that these are rough estimates and can vary depending on the specific study, data, and analysis.

I hope this helps you interpret your results!
