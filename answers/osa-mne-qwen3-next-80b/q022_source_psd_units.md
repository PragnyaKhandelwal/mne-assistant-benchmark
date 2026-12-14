When using `mne.minimum_norm.compute_source_psd_epochs` with dSPM, the resulting source-space power spectra are in **(A·m)²/Hz** — that is, current dipole moment squared per hertz.

This is because dSPM normalizes the minimum-norm estimate by the noise covariance, producing a *normalized* source estimate (unitless in terms of signal-to-noise), but the underlying source amplitude is still in **ampere-meter (A·m)**. Squaring this and dividing by frequency gives **(A·m)²/Hz**.

You can confirm this by checking the docstring of `compute_source_psd_epochs`:

The docstring confirms that `compute_source_psd_epochs` computes source power using the dSPM method, which normalizes the source estimates by noise, but the underlying unit remains tied to the dipole moment (A·m). Thus, the output power spectral density is in **(A·m)²/Hz**.

This is consistent with the physics of MNE: source estimates represent current dipoles, and PSD is the squared magnitude per frequency bin. Even with dSPM normalization, the *scale* of the source amplitude is preserved in physical units — only the *noise weighting* changes.

For visualization, you can label the y-axis as:  
**“Power (A²·m²/Hz)”** or **“dSPM Source Power (A²·m²/Hz)”**

If you’re comparing across subjects or studies, consider normalizing further (e.g., z-scoring or log-transforming) for interpretability, but the raw unit remains (A·m)²/Hz.

Would you like help plotting this with proper scaling or converting to dB?
