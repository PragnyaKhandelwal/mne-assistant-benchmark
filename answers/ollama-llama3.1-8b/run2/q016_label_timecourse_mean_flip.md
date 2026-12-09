A common issue when working with EEG/MEG source space data!

It sounds like you're experiencing what's often referred to as "flip ambiguity" or "negative/positive flip" issue. This occurs when you have a set of labels that can be either positive (above the surface) or negative (below the surface) in the source space, depending on the hemisphere.

Here are a few suggestions to address this issue:

1. **Define labels with consistent orientation**: Make sure the labels you're using are defined consistently across all participants, with the same orientation (e.g., all positive or all negative). You can use tools like FreeSurfer's `mris_calculate_normal` or `mne-python`'s `mne.read_source_space` to ensure consistent label orientation.
2. **Flip the labels**: If some labels are consistently positive and others consistently negative, you can manually flip the labels for the corresponding hemispheres. For example, if you have a label that's positive in the left hemisphere, flip it to be negative in the right hemisphere. You can use `mne.transforms.invert_label_transform` to flip the label.
3. **Use a consistent orientation for group averaging**: When computing the group average, make sure to use a consistent orientation for all labels. You can do this by using `mne.extract_label_time_course` with the `mode="mean_flip"` parameter, which will automatically flip the labels for the corresponding hemispheres.
4. **Compute group average separately for each hemisphere**: If the issue is limited to specific labels or hemispheres, consider computing the group average separately for each hemisphere. This way, you can avoid the flip ambiguity issue altogether.
5. **Use a different source space or spatial filter**: If the above suggestions don't work, it might be worth exploring alternative source spaces (e.g., cortical surface-based source spaces) or spatial filters (e.g., beamformer-based source reconstruction) that are less prone to flip ambiguity.

Remember to document your approach and any decisions you make regarding label orientation, as this can impact the interpretation of your results.
