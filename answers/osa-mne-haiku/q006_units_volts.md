Create the info with `mne.create_info`, scale the µV values to volts, and pass both to `mne.EpochsArray`:

```python
import mne

info = mne.create_info(ch_names=ch_names, sfreq=sfreq, ch_types='eeg')
epochs = mne.EpochsArray(data * 1e-6, info)  # µV -> V (MNE stores EEG in volts)
```

## Why the scaling matters

MNE stores EEG in SI units, so the values must be in volts. The `reject` thresholds use the same convention, for example eeg=40e-6,  # unit: V (EEG channels).[1] Without the `* 1e-6`, MNE would treat a 10 µV signal as 10 V, and plots would show amplitudes a million times too large. Multiplying by `1e-6` at construction keeps the stored data consistent with everything else in MNE.

## Other details

- **Time axis:** tmin: Start time before event.[1] If nothing provided, defaults to 0. If your epochs start before the event (e.g., at -200 ms), pass `tmin=-0.2`.
- **Events:** The `events` argument is optional here. If you omit it, MNE builds a default event array, but you can pass your own if you need specific event IDs for later selection.
- **Montage:** If you want topomaps or sensor plots, add a montage afterward with `epochs.set_montage('standard_1020')` (use names that match your channels).

Then `epochs.average().plot()` will show ERPs in µV on the axis.

Would you like help with:
1. Adding a montage and checking the channel locations?
2. Setting `tmin` and baseline correction for your epoch window?
3. Plotting the ERP with `epochs.average().plot_joint()` or comparing conditions?
