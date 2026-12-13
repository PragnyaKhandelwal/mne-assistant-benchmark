When reporting your filter settings in a paper, it's important to specify both the type of filter and its parameters. Based on the information provided and the documentation, here are the parameters you should report:

1. **Filter Type**: You filtered your data with `raw.filter(0.1, 40)`. The `raw.filter` method uses an IIR filter by default (`method='iir'`). So, you should report that you used an IIR filter.

2. **Filter Order**: For IIR filters, the order is typically specified. Since you didn't explicitly set the `filtorder` parameter, it defaults to 4. So, you should report that the filter order is 4.

3. **Cutoff Frequencies**: You specified `l_freq=0.1` and `h_freq=40`. These are the lowpass and highpass cutoff frequencies, respectively.

4. **Highpass**: Since `l_freq` is less than `h_freq`, it indicates a band-pass filter.

Here is how you might report this in your paper:

"I applied an IIR band-pass filter with a cutoff frequency of 0.1 Hz (low-pass) and 40 Hz (high-pass), using a filter order of 4."

### Where to Find These Parameters

- **Filter Type and Order**: These parameters are passed directly to the `raw.filter` method. You can check the `method` parameter (which defaults to `'iir'`) and the `filtorder` parameter (which defaults to 4).

- **Cutoff Frequencies**: These are also passed directly to the `raw.filter` method. You can verify them using the `l_freq` and `h_freq` parameters.

### Example Code for Reporting

Here's a Python snippet that you might include in your paper to demonstrate the filtering:

```python
import mne

# Assuming `raw` is your Raw object
raw.filter(l_freq=0.1, h_freq=40, method='iir', filtorder=4)
```

By specifying these parameters, you ensure that anyone reading your paper can replicate your filtering process, maintaining the reproducibility of your research.
