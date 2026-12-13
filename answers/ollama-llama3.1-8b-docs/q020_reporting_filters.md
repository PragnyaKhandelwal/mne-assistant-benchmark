You can find the filter settings used in `raw.plot()` by looking at the parameters passed to the `raw.filter()` method. However, the filter settings shown in `raw.plot()` do not necessarily match the ones used in the actual filtering.

To report the filter settings used in your actual filtering, you should report the parameters passed to the `raw.filter()` method, which are `l_freq=0.1` and `h_freq=40`. 

The filter settings shown in `raw.plot()` are determined by the `filtorder` parameter, which is 16 in this case. However, the `filtorder` parameter is only used when the `method` parameter is set to `'iir'`, and it specifies the order of the IIR filter used in the plot. In this case, the `method` parameter is not explicitly set, so it defaults to `'iir'`. 

Therefore, to report the filter settings used in your actual filtering, you should report the parameters `l_freq`, `h_freq`, and `method` as `'iir'`. The `filtorder` parameter is not relevant to the actual filtering and can be ignored.

Here is an example of how you could report the filter settings:

"We filtered our data with a band-pass filter of 0.1-40 Hz using an IIR filter with 16th order (method='iir' with filtorder=16 in the plot)."

Note that the `raw.plot()` method uses the filter settings to plot the data, but it does not change the actual filtered data. Therefore, the filter settings shown in the plot do not affect the filtered data.
