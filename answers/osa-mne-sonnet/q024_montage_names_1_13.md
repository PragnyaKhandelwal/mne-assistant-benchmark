## Add a template montage

Build a standard montage with `make_standard_montage`, then apply it to `raw` with `set_montage`. This modifies `raw` in place.

```python
import mne

montage = mne.channels.make_standard_montage("standard_1020")
raw.set_montage(montage, match_case=False, on_missing="warn")

raw.plot_sensors(show_names=True)           # check the positions
raw.compute_psd().plot_topomap()            # topomaps now work
```

## Notes

- `make_standard_montage` reads a generic built-in standard montage that ships with MNE-Python.[1] You can list the available names with `mne.channels.get_builtin_montages()`.[2] Examples are `standard_1020`, `standard_1005`, and `biosemi64`. Pick the one that matches your cap.
- `match_case=False` stops capitalization differences (e.g. `FP1` vs `Fp1`) from causing mismatches.
- `on_missing="warn"` (or `"ignore"`) applies when some of your channel names aren't in the montage. The default raises an error.
- These are template positions, not individual digitized ones. Individualized (digitized) electrode positions should be read in with functions such as `read_dig_captrak`, `read_dig_polhemus_isotrak` or `read_dig_hpts`, or built manually with `make_dig_montage`.[1]
- Positions are only set for EEG-type channels. Make sure your channels are typed as `eeg`, using `raw.set_channel_types()` if needed.

## Next steps

- Do you want to rename channels that don't match the montage, using `raw.rename_channels`?
- Do you want to plot topomaps of evoked data or band power?
- Do you want to compare the built-in montages and their coordinate frames?
