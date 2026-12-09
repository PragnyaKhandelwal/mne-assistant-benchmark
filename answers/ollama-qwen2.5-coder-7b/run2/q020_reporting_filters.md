When reporting your filter settings in a paper, it's crucial to provide the exact parameters that were used to apply the filter to your data. This includes the type of filter, the cut-off frequencies, and any other relevant settings. Based on the information you provided, here are the parameters you should report:

1. **Filter Type**: Butterworth
   - Butterworth filters are known for their flat frequency response in the passband and their rolloff in the stopband.

2. **Cut-off Frequencies**:
   - Low-pass cut-off frequency: 0.1 Hz
   - High-pass cut-off frequency: 40 Hz

3. **Order of the Filter**: 16th-order
   - The order of the filter determines the steepness of the transition between the passband and the stopband. A higher order filter will have a steeper transition but may also introduce more phase distortion.

### Where to Find These Parameters
- **Filter Function Call**: Since you explicitly called `raw.filter(0.1, 40)`, these parameters are directly from your code.
- **Documentation**: Check the documentation of the software or library you are using (`mne`, `neurodsp`, etc.) to ensure you have a clear understanding of how these parameters are applied.
- **Configuration Files**: If your filtering was set up through a configuration file or script, review those for any additional parameters that might have been set.

### Reporting the Parameters
In your paper, you should clearly state these parameters in a consistent manner. For example:

- **Filter Type**: Butterworth
- **Cut-off Frequencies**: 0.1 Hz (low-pass) and 40 Hz (high-pass)
- **Filter Order**: 16th-order

Additionally, if you are using a specific software package, it might be helpful to include a reference to the documentation or a brief explanation of how the filter function works in that software.

### Example in a Paper Section
Here’s how you might include this information in a section of your paper:

"In this study, we applied a 16th-order Butterworth bandpass filter to the raw data, with cut-off frequencies set at 0.1 Hz and 40 Hz to isolate the frequency range of interest."

By providing these specific details, you ensure that your analysis is reproducible and that other researchers can understand and verify your methodology.
