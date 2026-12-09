When dealing with time-frequency analysis, it's important to carefully consider how to handle edge effects and artifacts that can distort your results. Given that your window of interest is from -0.2 to 0.8 seconds and you want to avoid artifacts near the edges of your long epochs (-1 to 2 seconds), you should carefully decide how to handle rejection of data.

### Rejection Within Your Window of Interest

**Pros:**
- **Preservation of Signal Integrity:** By rejecting only within your window of interest, you preserve the core signal information you are interested in analyzing.
- **Reduced Trial Dropouts:** Trials with artifacts outside your window will still be considered, reducing the number of trials you need to exclude.

**Cons:**
- **Potential Artifacts in Epochs:** If the artifacts near the edges are significant and they affect the signal within your window, they could still influence your results. However, with careful analysis, you can mitigate this risk.
- **Complexity in Rejection Criteria:** You might need to define more complex rejection criteria to ensure that only relevant artifacts are rejected.

### Rejection on Full Epoch

**Pros:**
- **Simpler Criteria:** Applying rejection criteria to the full epoch simplifies the process and makes it easier to implement.
- **Consistent Rejection:** All trials are treated uniformly, which might be beneficial if the edge artifacts are consistently affecting the entire epoch.

**Cons:**
- **Increased Trial Dropouts:** This method increases the likelihood of dropping trials with edge artifacts, which might reduce the statistical power of your analysis.
- **Potential Loss of Important Information:** Trials with edge artifacts might still contain valuable information within the window of interest.

### Recommendations

1. **Define Clear Rejection Criteria:** Whether you reject within your window or on the full epoch, define clear and consistent criteria. For example, you might reject epochs if the signal amplitude exceeds a certain threshold or if the phase coherence drops below a certain level within your window of interest.

2. **Evaluate Impact of Rejection:** Before applying rejection criteria, evaluate the impact on your data. You can do this by running a pilot analysis with and without the rejection criteria and comparing the results.

3. **Cross-Validation:** If possible, cross-validate your results by running analyses with different rejection criteria to ensure consistency and reliability.

4. **Documentation:** Document your choice of rejection criteria and the reasoning behind it, especially if it deviates from standard practices. This transparency will help others understand your methodology and replicate your results.

5. **Edge Effects Mitigation:** If edge artifacts are still a concern, consider additional methods to mitigate their impact, such as using tapered windows, filtering, or averaging techniques.

Ultimately, the best approach depends on the nature and severity of the artifacts near the edges of your epochs. By carefully considering the trade-offs and documenting your methods, you can make an informed decision that best suits your data and analysis goals.
