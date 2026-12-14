## Approach

Because Cz was the recording reference, it's an all-zero channel that isn't in your file. If you average only the electrodes you have, Cz's contribution is missing and the average is biased. Add Cz back as a zero channel, give it a position, then apply the average reference. `add_reference_channels` adds reference channels to data that were not included during recording.[1] The added channels consist of all zeros.

## Code

```python
import mne

# 1. Add the implicit reference back as a flat channel
raw.add_reference_channels("Cz")          # in-place by default for Raw

# 2. Give every channel (including Cz) a position
montage = mne.channels.make_standard_montage("standard_1020")  # match your cap
raw.set_montage(montage)

# 3. Mark any bad channels BEFORE re-referencing
# raw.info["bads"] = ["T7"]

# 4. Average reference (applied immediately, not as a projector)
raw.set_eeg_reference("average", projection=False)
```

## Notes

- **Order matters.** Mark bad channels before step 4, so they're excluded from the average. Cz is a valid channel and is included.
- **Montage.** Use the montage that matches your cap. If your channel names don't match it, `set_montage` will raise an error. Use `match_case=False` or rename the channels in that case.
- **Dropping Cz.** If you don't want Cz in later analyses, call `raw.drop_channels("Cz")` after re-referencing. The average will still be computed correctly.
- **Check.** `raw.info["custom_ref_applied"]` and the channel data should show that Cz is now non-zero.

I checked `add_reference_channels` against the docstring. I didn't pull the MNE-Python `set_eeg_reference` docstring, because my search only returned the MNE-LSL version. The `'average'` option and `projection` argument above are from my knowledge of the MNE-Python API.

## Next steps
- Do you want to look at the EEG reference tutorial for more detail on projectors versus applying the reference directly?
- Are some of your channels bad or interpolated? I can show how that fits into the order of steps.
- Do you want to confirm your cap's montage name so Cz gets the right position?
