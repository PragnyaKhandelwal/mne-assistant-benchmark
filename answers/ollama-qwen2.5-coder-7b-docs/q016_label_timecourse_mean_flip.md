The issue you're encountering is likely due to the difference in orientation of the source space normals within the labels for different participants. This can lead to a 180-degree phase shift when averaging the time courses, resulting in the negative and positive values you're seeing.

To address this issue, you can use the 'pca_flip' mode instead of 'mean_flip'. The 'pca_flip' mode applies singular value decomposition (SVD) to the time courses within each label and uses the first right-singular vector as the representative label time course. This signal is scaled so that its power matches the average (per-vertex) power within the label, and sign-flipped by multiplying by np.sign(u @ flip), where u is the first left-singular vector and flip is the same sign-flip vector used when mode='mean_flip'. This sign-flip ensures that extracting time courses from the same label in similar STCs does not result in 180° direction/phase changes.

Here's an example of how you can modify your code to use the 'pca_flip' mode:

```python
label_tc = mne.extract_label_time_course(stc, labels, src, mode="pca_flip")
```

By using the 'pca_flip' mode, you can effectively reduce the phase shift and obtain a more consistent group average of the time courses across participants.
