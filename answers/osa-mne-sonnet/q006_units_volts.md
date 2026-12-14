## Key point: MNE uses volts

MNE stores EEG data in **volts** internally. If you pass microvolt values unchanged, ERP plots will be off by a factor of 1e6. Convert first, then build the object. The `EpochsArray` docstring says `data` has shape (n_epochs, n_channels, n_times), and the "Notes" section describes the proper units of measure.[1] The snippet I retrieved was truncated before those notes, so the volts requirement comes from MNE's general convention, not from the text I retrieved.

## Code

```python
import mne

info = mne.create_info(ch_names=ch_names, sfreq=sfreq, ch_types="eeg")
epochs = mne.EpochsArray(data * 1e-6, info, tmin=-0.2)  # µV -> V
```

- `tmin` is the time of the first sample relative to the event. It defaults to 0 if you don't provide it, so set it to match your export (e.g.[1] `-0.2` for a 200 ms baseline).
- Use `data * 1e-6` rather than `data *= 1e-6` if you want to keep the original array unchanged.
- If your export has no events array, `EpochsArray` creates a default one. Pass `events` and `event_id` if you need to separate conditions.

## Checks

```python
epochs.average().plot()   # axes should read in µV, with plausible ERP amplitudes (~1–20 µV)
```

You'll also need electrode positions for topomaps:

```python
epochs.set_montage("standard_1020")
```

## Next steps
- Do you want to attach event IDs and condition labels so you can do `epochs["condition"]`?
- Should I show how to set a montage that matches your channel names?
- Do you need baseline correction or filtering after creating the object?
