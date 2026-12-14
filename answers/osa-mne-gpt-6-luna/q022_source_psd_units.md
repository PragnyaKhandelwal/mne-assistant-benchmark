## Y-axis units

For a dSPM source estimate, use **1/Hz** (or **Hz⁻¹**) for the power spectral density: dSPM amplitudes are noise-normalized and dimensionless, and PSD is power per unit frequency. `compute_source_psd_epochs` computes source PSD and supports `method="dSPM"`.[1]

So label the axis, for example, **dSPM²/Hz** or **1/Hz**—not **V²/Hz** or **(A·m)²/Hz**. If you plot PSD in decibels, specify the reference used for the conversion.

If you share whether you’re plotting linear or dB values, I can suggest an exact axis label or help interpret the returned object.
