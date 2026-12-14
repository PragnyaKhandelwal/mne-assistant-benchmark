## What's going on

The most likely cause is a bad channel that was still included when you averaged. Average referencing subtracts the mean of all EEG channels from every channel. If one channel is noisy or drifting, its noise goes into that mean. The mean is then subtracted from every channel, so every channel shows the same fluctuation.

A forum thread points the same way. It says bad channels are ignored when setting the EEG reference. That only helps if the channel is already in `raw.info['bads']` when you call `set_eeg_reference`. This is my diagnosis, so check it against your data.

## Fix

Undo the bad average by reloading the data or re-referencing from the original. Then mark bads first and average-reference afterwards:

```python
raw = mne.io.read_raw_fif("data_raw.fif", preload=True)  # reload: the bad average is baked in

raw.plot()                      # find flat/noisy channels
raw.info["bads"] = ["Fp1", "T7"]  # replace with your bad channels

raw.set_eeg_reference("average", projection=False)  # bads are excluded from the mean
```

Notes:
- `projection=False` is the default.[1] It applies the average reference to the data directly. With `projection=True`, the reference is added as a projection and isn't applied until you call `apply_proj`. If your plot still looks wrong after setting a projector, check whether `raw.apply_proj()` was called.
- If you interpolate bad channels later, a forum thread asks whether the average reference should be recomputed after interpolation. In that case, call `raw.set_eeg_reference("average")` again after `raw.interpolate_bads()`.

## Related reading
- [Average referencing thread](https://mne.discourse.group/t/average-referencing-eeg-data/3136)
- [Re-referencing after interpolation](https://mne.discourse.group/t/should-average-reference-be-recomputed-after-post-ica-channel-interpolation/11905)
- [EEG referencing tutorial](https://mne.tools/stable/auto_tutorials/preprocessing/55_setting_eeg_reference.html)

## Next steps
1. I can show how to detect bad channels automatically, for example with the PREP-style `pyprep` package.
2. I can show the order for interpolation, ICA and re-referencing.
3. If all channels are still noisy after this, tell me whether you used a reference channel such as a mastoid. I can help check for a bad original reference.
