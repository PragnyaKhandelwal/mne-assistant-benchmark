**Short answer:** Covariance estimation does exclude annotated segments by default. I could not confirm that source estimation does, so I would not assume it.

## Covariance (`compute_raw_covariance`)
Annotated segments are excluded by default. The `reject_by_annotation` parameter defaults to True, and epochs overlapping with segments whose description begins with 'bad' are rejected.[1] If False, no rejection based on annotations is performed. Any annotation whose label starts with "bad" (e.g., `bad_manual`) will trigger this.

## Source estimates (`apply_inverse_raw`)
This is the step I could not verify. The docstring describes applying the inverse operator to Raw data, with `start` and `stop` as sample indices.[2] It does not mention annotations, so I could not confirm that bad spans are skipped. Treat the output as covering the full recording unless you crop the data first, for example with `raw.crop(tmin, tmax)` for each good span, or pass explicit `start`/`stop` values.

## Epochs
`mne.Epochs` accepts a `reject_by_annotation` argument. From my general knowledge (not confirmed in this session's docs), it defaults to True and drops epochs overlapping `bad*` annotations. Check the Epochs docstring for your MNE version before relying on it.

## Suggested checks
- Confirm the labels: your manual annotations must start with "bad" (or `BAD_`) to be recognized.
- Check `raw.annotations` and `epochs.drop_log` to verify exclusion.

Follow-up options:
1. Would you like help cropping raw data into good segments before `apply_inverse_raw`?
2. Do you want to see how to check your annotation labels and drop logs?
3. Should I search the forum for issues with bad annotations in covariance or source estimation?
