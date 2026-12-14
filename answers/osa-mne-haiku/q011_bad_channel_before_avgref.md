## What's happening

An average reference subtracts the mean of all good EEG channels from every channel. If one channel is very noisy but **isn't marked bad**, its noise enters that mean and is spread across every channel at roughly 1/N weight, so all channels pick up the same fluctuations. The re-referencing itself is working as intended. The problem is the input. As the tutorial notes, the average reference does not affect channels marked as "bad", nor include them when computing the average.[1] So a noisy channel that is still unmarked is the likely culprit. Non-EEG channels (EOG, ECG, misc) that are typed as EEG would cause the same leakage, so check `raw.get_channel_types()` too.

## Fix

Find the noisy channel(s) before re-referencing, mark them bad, and re-reference. Subtraction can't be cleanly undone, so if `raw` was already re-referenced in place, reload the original file first.

```python
raw = mne.io.read_raw_fif("sub-01_raw.fif", preload=True)  # original data

raw.info["bads"] += ["T7"]  # channels you identified as noisy (example name)
raw.set_eeg_reference("average", projection=True)  # add average ref as a projector
raw.apply_proj()  # apply it so raw holds average-referenced data
```

Using `projection=True` makes the reference a projector first, which the docs describe as the average reference is added as a projection and is not applied to the data until you call `apply_proj`.[2] This lets you check the effect with `raw.plot(proj=True/False)` before committing.

## Notes

- If you plan source modelling, skip `apply_proj()`. The docs strongly recommend the average-reference-as-projection approach for inverse imaging.[1]
- Mark bad channels before referencing, not after, so the average is computed over clean channels only.

Follow-up options:
- How do I detect noisy channels automatically (e.g., per-channel variance or PSD)?
- Should I interpolate bad channels before or after average referencing?
- How do I set up the average reference for source localization?
