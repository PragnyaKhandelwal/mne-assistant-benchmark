It's not necessarily an error if the power spectra differ between epochs of different durations, especially at low frequencies. Let's break down the reasons why this might happen:

1. **Windowing Effects**: When you calculate the power spectrum using epochs of different durations, you are applying different types of windowing effects. In spectral analysis, windowing introduces spectral leakage, which can distort the spectrum. Shorter epochs might have less leakage, while longer epochs might have more. This can lead to differences in the apparent spectral power at different frequencies.

2. **Frequency Resolution**: The frequency resolution of the spectrum is inversely proportional to the length of the epoch. Shorter epochs provide higher frequency resolution, while longer epochs provide lower frequency resolution. This means that shorter epochs might capture finer details at higher frequencies, while longer epochs might average out the spectrum more, leading to differences at low frequencies.

3. **Baseline Correction**: Differences in baseline correction between epochs can also contribute to differences in the spectra. If the baseline correction method is applied differently (e.g., different epochs are corrected to different baseline conditions), this could lead to differences in the power spectra.

4. **Artifacts**: Shorter epochs are more susceptible to artifacts such as eye blinks, muscle movements, or other non-physiological signals. These artifacts might be more prominent in short epochs and could affect the computed power spectra.

5. **Statistical Variability**: There might be some inherent statistical variability in the data that is amplified when using different epoch lengths. This variability could manifest as differences in the power spectra, especially at low frequencies where the power is generally lower.

### Recommendations:
1. **Consistency in Epoch Lengths**: If possible, try to use the same epoch length for all your analyses. This will help you make more direct comparisons and reduce potential confounds.

2. **Baseline Correction**: Ensure that your baseline correction is consistent across all epochs. If baseline correction is done differently, it could introduce artificial differences in the power spectra.

3. **Filtering**: Apply the same low-pass and high-pass filters to all your epochs. This will help reduce differences due to filtering artifacts.

4. **Artifact Removal**: Implement robust artifact removal techniques to minimize non-physiological signals in all epochs. This might help reduce differences due to artifacts.

5. **Statistical Analysis**: Use appropriate statistical methods to compare the power spectra from different epochs. This might help you understand if the differences are significant and meaningful.

If you still observe significant differences despite these considerations, it might be worth investigating further to understand the underlying causes.
