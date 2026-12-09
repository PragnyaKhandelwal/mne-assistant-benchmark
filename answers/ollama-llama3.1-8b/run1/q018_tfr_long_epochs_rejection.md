A classic time-frequency analysis conundrum!

You're trying to balance the need to avoid edge effects with the need to reject trials with artifacts. Here are some pros and cons to consider:

**Pros of rejecting only within the window of interest:**

1. **More trials are retained**: By rejecting only within the window of interest, you're more likely to retain trials that are clean, except for the artifacts within the specific time window.
2. **Focus on the region of interest**: You're only rejecting trials with artifacts within the specific time window, which is your region of interest.

**Cons of rejecting only within the window of interest:**

1. **Increased risk of noise leakage**: If there are significant artifacts outside the window of interest, rejecting only within that window may not be enough to prevent noise leakage into the analysis.
2. **Potential bias**: If the artifacts are not randomly distributed, rejecting only within the window of interest might introduce bias in your analysis.

**Alternative approaches:**

1. **Use a different rejection criterion**: Instead of rejecting based on artifacts, consider using a different criterion, such as based on the amplitude or frequency content of the signal.
2. **Apply a different windowing function**: You could try using a windowing function that is more aggressive near the edges, such as a Hann window or a tapering function.
3. **Pad the data**: You could pad the data with zeros or a suitable substitute value (e.g., the mean of the signal) to extend the signal outside the window of interest.
4. **Use a robust time-frequency method**: Some time-frequency methods, such as the Continuous Wavelet Transform (CWT), are more robust to edge effects and might not require rejecting trials.

**Your question's specific implementation:**

If you decide to reject only within the window of interest, you can use `reject_tmin` and `reject_tmax` with `tmin` set to -0.2 s and `tmax` set to 0.8 s. This will reject trials that have artifacts within the specified time window.

In summary, rejecting only within the window of interest can be a good approach, but be aware of the potential risks and consider alternative methods to ensure the integrity of your analysis.
