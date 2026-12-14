## Recommended code

Since you plan to do source localization, add the average reference as a **projector**:

```python
raw.set_eeg_reference("average", projection=True)  # modifies raw in place
```

This adds the projector but doesn't apply it yet. The tutorial notes that "Average reference projection was added, but has not been applied yet.[1] Use the apply_proj method to apply it." You don't have to apply it manually. Later steps such as `mne.Epochs(..., proj=True)` and the inverse computation will use it. If you want it applied to `raw` right away, call `raw.apply_proj()`.

## Why a projector for source modeling

- It is **strongly recommended** to use the average-reference-as-projection approach for source modeling.[1] A specific reference sensor, or an average of a few sensors, spreads the forward model error from those sensors into all sensors.
- An average reference projector adapts if channels are dropped, so the signal stays zero-mean when source modeling is performed.[1] Subtracting the average in the traditional way gives no such guarantee.
- When performing inverse imaging, MNE-Python raises a `ValueError` if EEG channels are present and something other than an average reference projector has been specified.[1]

## Things to check first

- **Bad channels:** mark them in `raw.info['bads']` before referencing. Bad channels are not affected by re-referencing, and they are not included when the average is computed.[1]
- **Original reference electrode:** For average referencing in sensor-space analyses, the original reference electrode should be present as a zero-filled channel.[1] If it isn't, add it with `mne.add_reference_channels()` before calling `set_eeg_reference()`. This avoids biasing the reference. Adding it is non-destructive (it returns a copy by default, or use `copy=False`).
- **Other projectors:** Unapplied SSP projectors on the EEG channels block non-projector re-referencing.[1] Adding the reference as a projector avoids that constraint.

Tutorial: [Setting the EEG reference](https://mne.tools/stable/auto_tutorials/preprocessing/55_setting_eeg_reference.html)

## Next steps

- Do you want a snippet for adding the missing reference channel with `add_reference_channels` first?
- Should I show how the projector carries through `Epochs` → `compute_covariance` → `make_inverse_operator` → dSPM?
- Do you need help setting up the forward model (BEM, source space, coregistration) for EEG?
