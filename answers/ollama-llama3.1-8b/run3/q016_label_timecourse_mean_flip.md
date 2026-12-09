A common problem when working with source space estimates!

When you get different signs (positive or negative) for the same label across participants, it's usually due to the fact that the source space is not aligned across participants. Here are a few possible solutions:

1. **Use a more robust method**: Instead of `mode="mean_flip"`, try `mode="mean"` or `mode="mean_log"` (if you're using a log-spaced source space). These methods are more robust to sign differences.
2. **Apply a common flip**: If you have a reference participant, you can apply the same flip to all participants to ensure they have the same sign in the source space. You can use `mne.transforms.apply_inverse_trans` to apply the flip.
3. **Re-orient the source space**: Re-orient the source space to a common orientation (e.g., Talairach) for all participants. You can use `mne.source_space.reorient` to re-orient the source space.
4. **Compute group-level estimates**: Instead of computing individual estimates and then averaging, you can compute group-level estimates using `mne.source_estimate.group_time_frequency_source_pca`. This method is more robust to sign differences.
5. **Use a more recent version of MNE**: The latest versions of MNE (>= 0.23) have improved source space alignment and estimation methods that might help mitigate this issue.
6. **Check your data**: Double-check your data for any inconsistencies or artifacts that might be causing the sign differences. For example, make sure that your source space is not too sparse or too dense, and that your data is properly cleaned and preprocessed.

If none of these solutions work, please provide more details about your data and the specific steps you took to compute the source estimates, and I'll be happy to help you troubleshoot further!
