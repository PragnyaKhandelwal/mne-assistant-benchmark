A classic problem in neuroimaging analysis!

The issue you're facing is likely due to the fact that the `mode="mean_flip"` aggregation method can introduce a sign flip in the time courses. When `mean_flip` is used, the time series at vertices whose orientation is more than 90° different from the dominant direction are sign-flipped. This can lead to a situation where some participants have positive values in a label, while others have negative values, due to the sign flip.

To avoid this issue, you can try the following:

1. Use `mode="mean"` instead of `mode="mean_flip"`. This will average the time courses across vertices at each time point, without introducing any sign flips.
2. If you need to use `mode="mean_flip"` for some reason, you can try to align the source space orientations across participants before extracting the time courses. This can be done by using a surface-based alignment method, such as `mne.frechet_surfer` or `mne.surface_alignment`.
3. If you still want to use `mode="mean_flip"`, you can try to remove the sign flip by applying the inverse operation to the extracted time courses. This can be done by multiplying the time courses by `np.sign(u @ flip)`, where `u` is the first left-singular vector and `flip` is the same sign-flip vector used when `mode="mean_flip"`.

Here's some example code to illustrate the first suggestion:
```python
import mne

# Assuming stc is a SourceEstimate object
label_tc = mne.extract_label_time_course(stc, labels, src, mode="mean")
```
By using `mode="mean"`, you should get a consistent sign for the time courses across participants.
