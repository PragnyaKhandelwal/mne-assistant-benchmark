You can apply a built-in template montage with `set_montage()`, which updates `raw.info` directly. Calling it without assignment modifies `raw` in place.

## Add the template positions

```python
raw.set_montage("standard_1020", on_missing="warn")
```

`on_missing` controls what happens when a channel has no coordinate. If a string or DigMontage is specified, the existing channel information will be updated with the channel positions from the montage.[1] The `on_missing` option can be 'raise' (default) to raise an error, 'warn' to emit a warning, or 'ignore' to ignore when channels have missing coordinates.[1] Use `'warn'` so non-EEG channels such as EOG or stim don't stop the call.

## Notes

- **Name matching:** `match_case=True` is the default, so `FP1` will not match `Fp1`. Pass `match_case=False` if your channel names are uppercase.
- **Available montages:** Get a list of all standard montages shipping with MNE-Python.[2] Use `mne.channels.get_builtin_montages()` to check names. Other 10-20 variants may be available as well.
- **Template, not individual, positions:** The built-in montages are generic. Read a generic (built-in) standard montage that ships with MNE-Python.[3] Setting positions to None removes them from the Info.[1]

## Verify and plot

```python
raw.plot_sensors(show_names=True)
```

After this, `raw.info` has positions for the matched channels, so topomap plotting (e.g., `evoked.plot_topomap()`) will work. I haven't verified the exact behavior on MNE 1.13 specifically, so check the release notes if you see unexpected results.

Would you like help with:
1. Handling uppercase or nonstandard channel names with `match_alias`?
2. Plotting topomaps from an `Evoked` or `Epochs` object?
3. Using your own digitized electrode positions instead of a template?
