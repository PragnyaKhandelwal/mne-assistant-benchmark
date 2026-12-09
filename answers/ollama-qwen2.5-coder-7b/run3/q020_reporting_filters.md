To report your filter settings in a paper, you should specify the type of filter, the cut-off frequencies, and any additional parameters used. Based on the information you provided, your filter is a 16th-order Butterworth filter with a low-pass cut-off frequency of 40 Hz. The high-pass cut-off frequency is not explicitly mentioned, but you mentioned a low-pass cut-off frequency of 0.1 Hz, so we can assume it is a band-pass filter.

Here's how you can report your filter settings:

### Filter Type and Order
- **Filter Type:** Butterworth
- **Filter Order:** 16th-order

### Cut-off Frequencies
- **Low-pass Cut-off Frequency:** 40 Hz
- **High-pass Cut-off Frequency:** 0.1 Hz (assuming a band-pass filter)

### Additional Parameters
- **Filter Design Method:** Default (usually least squares)
- **Implementation Method:** Default (usually finite impulse response)

### Where to Find Additional Parameters
1. **Documentation:** Refer to the documentation of the library you are using (e.g., MNE-Python) for more details on the default settings for filter design and implementation.
2. **Source Code:** If you are using a custom or modified version of the filter function, check the source code to find any additional parameters that were set.
3. **Code Inspection:** Inspect the code where the filter is applied to see if any additional parameters were passed to the filter function.

### Example Report
Here's an example of how you might report your filter settings in a paper:

```plaintext
**Filter Settings:**
- **Type:** Butterworth
- **Order:** 16th-order
- **Low-pass Cut-off Frequency:** 40 Hz
- **High-pass Cut-off Frequency:** 0.1 Hz
- **Filter Design Method:** Least squares
- **Implementation Method:** Finite impulse response
```

By providing these details, you ensure that your readers can understand the exact filter settings you used in your analysis, which is crucial for reproducibility and validation of your results.
