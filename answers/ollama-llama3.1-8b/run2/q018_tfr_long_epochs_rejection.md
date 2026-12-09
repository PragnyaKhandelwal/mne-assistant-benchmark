The eternal struggle with edge effects in time-frequency analysis!

You're absolutely right to consider rejecting only within your window of interest, especially if you're using long epochs to avoid edge effects in the first place.

Rejecting only within the window of interest (using `reject_tmin` and `reject_tmax`) can be a good approach, but it depends on the nature of your data and the type of analysis you're performing. Here are some pros and cons to consider:

**Pros:**

1. **Preserves more trials**: By rejecting only within the window of interest, you'll retain more trials that are otherwise rejected due to artifacts near the edges.
2. **More robust analysis**: With more trials, your time-frequency analysis will be more robust and representative of the underlying signal.

**Cons:**

1. **Increased risk of noise propagation**: If the artifacts near the edges are significant, they might still contaminate your window of interest, potentially leading to inaccurate results.
2. **Edge effects may still be present**: Depending on the type of analysis and the length of your window of interest, edge effects might still be present, even if you're only considering the central portion of the epoch.

To minimize the risks, you could consider the following approaches:

1. **Use a robust time-frequency analysis method**: Methods like wavelet analysis or Morlet wavelet analysis are more robust to edge effects than traditional Fourier-based methods.
2. **Apply additional preprocessing**: Before performing time-frequency analysis, you could apply additional preprocessing steps, such as removing outliers, applying a noise reduction algorithm, or using a band-pass filter to reduce high-frequency artifacts.
3. **Visual inspection**: Carefully inspect your data to ensure that rejecting only within the window of interest doesn't compromise the accuracy of your analysis.

In summary, rejecting only within the window of interest can be a good approach, but be aware of the potential risks and consider additional preprocessing steps or more robust time-frequency analysis methods to ensure the accuracy of your results.
