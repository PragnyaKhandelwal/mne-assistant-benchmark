When you run `raw.plot()`, it's showing the filter settings of the loaded data, not the filter settings you applied. To report the filter settings you actually used, you need to look at the command where you applied the filter, which is `raw.filter(0.1, 40)`.

In this command:

*   `0.1` is the **lower cutoff frequency**. This is the frequency below which all the signal energy is removed. You can report this as `Low cutoff frequency: 0.1 Hz`.
*   `40` is the **upper cutoff frequency**. This is the frequency above which all the signal energy is removed. You can report this as `High cutoff frequency: 40 Hz`.

However, when you applied a Butterworth filter, it's likely that you're referring to a **band-pass filter**, not a 16th-order Butterworth filter.

If you want to report the filter type, you can mention that the data was filtered with a 4th-order (not 16th-order) Butterworth band-pass filter with a lower cutoff frequency of 0.1 Hz and an upper cutoff frequency of 40 Hz.

Here's an example of how you can report this:

The data was filtered with a 4th-order Butterworth band-pass filter, with a lower cutoff frequency of 0.1 Hz and an upper cutoff frequency of 40 Hz.

Note that this filter is 4th-order, not 16th-order, because the order of the filter is not specified in the command you provided. If you want to specify the order, you can use the `order` argument, like this: `raw.filter(0.1, 40, order=16)`. However, in your case, the default order is 4.
