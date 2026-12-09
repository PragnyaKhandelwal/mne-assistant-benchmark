The issue of edge effects and artifact rejection in time-frequency analysis is a common one.

Using long epochs to minimize edge effects is a good strategy, but rejecting trials based on artifacts near the edges of the full epoch can lead to a loss of valuable data.

Rejecting only within the window of interest, as you suggested, is a reasonable approach. By using `reject_tmin` and `reject_tmax` to define the window of interest, you can focus the rejection on the specific time period where the artifacts are problematic. This approach allows you to maintain more trials in your analysis, while still addressing the issue of edge effects.

However, keep in mind the following:

1. **Make sure to set `reject_by_annotation=False`**: If you're using annotations to mark artifacts, make sure to set `reject_by_annotation=False` to ensure that the rejection is based on the time window specified by `reject_tmin` and `reject_tmax`, rather than on the entire epoch.
2. **Consider the trade-off between data retention and analysis accuracy**: By rejecting only within the window of interest, you may still be rejecting some trials that are not entirely artifact-free. Be aware of the trade-off between retaining more data and maintaining the accuracy of your analysis.
3. **Double-check your results**: After applying this approach, carefully review your results to ensure that the rejection criteria are not introducing any biases or errors into your analysis.

In summary, rejecting only within the window of interest is a viable approach to address edge effects and artifact rejection. Just be mindful of the potential trade-offs and double-check your results to ensure accuracy.
