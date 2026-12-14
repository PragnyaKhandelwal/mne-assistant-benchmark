## Likely cause

Your dSPM estimates are probably non-negative. That happens when the inverse uses free or loose orientation with `pick_ori=None`. The `extract_label_time_course` docs say `mean_flip` assumes signed source estimates, such as those from a fixed orientation inverse or `pick_ori="normal"`.[1] For non-negative estimates, such as dSPM, sLORETA, or eLORETA magnitudes from a free or loose orientation inverse with `pick_ori=None`, the flipped vertices partially cancel the others, and the sign of the result can differ between subjects.

So the sign differences are an artifact of the flip, not a real effect.

## Fixes

**1. Magnitude data (dSPM, `pick_ori=None`): use `mode="mean"`.**
```python
tc = mne.extract_label_time_course(stcs, labels, src, mode="mean")
```
The result is non-negative for every subject, so the group average is consistent. You lose the polarity information.

**2. Signed data: use `pick_ori="normal"` with `mean_flip`.**
```python
stc = mne.minimum_norm.apply_inverse(evoked, inv, method="dSPM", pick_ori="normal")
tc = mne.extract_label_time_course(stc, labels, src, mode="mean_flip")
```
Polarity can still differ between subjects because of individual cortical folding. Check this before you average. If it's a problem, align signs to a reference, for example by correlating each subject's time course with the group template and flipping when the correlation is negative. This is a post-hoc choice, so report it.

**3. If polarity isn't meaningful for your question**, take the absolute value or the power, or use time-frequency or envelope measures instead.

## Questions for you
- What `pick_ori` and `loose` did you use in `apply_inverse`?
- Is your analysis about evoked polarity, or only about the amplitude of activity?

I can help set up the sign-alignment step or compare the `mode` options (`pca_flip`, `max`) if you want.
