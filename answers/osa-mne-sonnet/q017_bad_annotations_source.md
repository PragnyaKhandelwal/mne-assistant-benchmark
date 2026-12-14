## Short answer

It depends on the step. Annotations are only honored automatically if their description starts with `"bad"` (e.g. `BAD_artifact`), and even then only in some functions.

## Covariance and epochs: yes (by default)

- **`mne.compute_raw_covariance`**: `reject_by_annotation` defaults to `True`, so chunks overlapping segments whose description begins with `'bad'` are rejected.[1] The data are cut into `tstep`-long chunks, and any chunk that overlaps a bad annotation is dropped whole. A short `tstep` therefore discards less good data.
- **`mne.make_fixed_length_epochs` / `mne.Epochs`**: `make_fixed_length_epochs` has the same `reject_by_annotation=True` default. Epochs overlapping with segments whose description begins with 'bad' are rejected.[2] `mne.Epochs` has the same parameter.

## Source estimates from Raw: no

`apply_inverse_raw` has no annotation-handling parameter. It takes only `start` and `stop` sample indices to limit the data.[3] It will project every sample, including the annotated ones. If you want to skip bad spans, you need to do it yourself. You could build epochs first and use `apply_inverse_epochs`, which only sees the epochs that survived rejection. Alternatively, use `raw.get_data(reject_by_annotation="omit")` or crop the raw data by hand.

## Check it

Look at `epochs.drop_log` or the verbose log output to confirm which segments were dropped. Your annotations also need the `bad` prefix, for example:

```python
annot = mne.Annotations(onset=[10.], duration=[2.], description=['BAD_movement'])
raw.set_annotations(raw.annotations + annot)
```

## Next steps

- Should I show how to compute source estimates only on clean epochs (`make_fixed_length_epochs` → `apply_inverse_epochs`)?
- Do you want to know how `reject_by_annotation` affects filtering and `raw.get_data`?
- Are you using `compute_covariance` on epochs or an empty-room recording for the noise covariance?
