To report your filter settings accurately, you'll need to identify the type of filter used (`Butterworth` in your case, but note that the order mentioned in `raw.plot()` might be a mistake), the order of the filter, and the cutoff frequencies used.

### Identifying the Filter Type and Order

Since you've already confirmed the filter type is a Butterworth filter, you can skip reporting the type. However, it's worth noting that the order of the filter (16th-order) reported in `raw.plot()` is likely an error, as you specified a 0.1 Hz high-pass and 40 Hz low-pass cutoff in your `filter()` function, which doesn't directly correlate with a 16th-order filter.

### Finding the Cutoff Frequencies

You've already identified the cutoff frequencies as 0.1 Hz (high-pass) and 40 Hz (low-pass). These are the parameters you should report. The order of the filter should be stated as well, but given the mismatch between the plot's description and your actual filter settings, you might consider re-evaluating what was actually used in your analysis (e.g., if you indeed intended a Butterworth filter with custom cutoffs).

### Reporting Your Filter Settings

In your paper, report the filter settings as follows:

- Filter Type: Butterworth
- Filter Order: [The order you actually used, e.g., 2nd order for a low-pass or high-pass filter with two cutoffs]
- High-pass Cutoff Frequency: 0.1 Hz
- Low-pass Cutoff Frequency: 40 Hz

If you're unsure about the filter order, you can either re-evaluate your code to determine the correct order or clarify in your paper that you used a Butterworth filter with a custom high-pass and low-pass cutoff, without specifying a particular order.
