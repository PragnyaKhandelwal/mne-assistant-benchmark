## Short answer

**Not universally.** MNE treats annotations as bad spans when their descriptions start with `bad` (case-insensitive); other labels are not automatically excluded. Annotation-aware operations typically offer a `reject_by_annotation` option.[1]

- **Epochs:** `mne.Epochs` excludes epochs that overlap bad annotations by default (`reject_by_annotation=True`).[1]
- **Covariance:** `mne.compute_raw_covariance` has `reject_by_annotation=True` by default, so bad spans are excluded when estimating from continuous `Raw` data. If you compute covariance from `Epochs`, the epochs already rejected at epoch creation are not used.[2]
- **Source estimates:** Applying an inverse to `Raw` computes estimates over the selected raw time samples; `apply_inverse_raw` does not expose a `reject_by_annotation` option. So don’t assume bad spans are removed from a continuous source estimate—select or omit them explicitly if needed.[3]

For epoching, you can make the default explicit:

```python
epochs = mne.Epochs(
    raw, events, event_id, tmin, tmax,
    reject_by_annotation=True,
)
```

Check that your bad-segment labels begin with `BAD` (for example, `BAD_movement`), and inspect `epochs.drop_log` to verify which epochs were excluded. For continuous source estimates, the annotations remain metadata on the `Raw`; they do not themselves erase those samples.
