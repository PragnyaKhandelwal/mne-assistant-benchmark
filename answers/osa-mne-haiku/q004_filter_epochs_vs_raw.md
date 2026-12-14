## Short answer

Filter the **continuous Raw data before epoching** if you still have it. Filtering epochs works, but it is the less clean option.

## Why filter Raw first

Filtering creates transients at the edges of whatever data you filter. The MNE tutorial notes that filtering the `Raw` object will only introduce artifacts at the start and end of the recording (which is often far enough from the first and last epochs to have no affect on the analysis).[1] Filtering epochs instead puts edge artifacts into each trial, and your window is short.

Your window is -0.2 to 0.5 s, about 0.7 s total. A 1 Hz high-pass FIR filter has a long impulse response. In the tutorial, a 0.2 Hz high-pass gave a Filter length: 9911 samples (16.501 s), and the length scales roughly inversely with the transition bandwidth.[1] By that scaling, a 1 Hz high-pass would be a few seconds long, which is much longer than your epochs. This is my estimate, not a number from the docs, but it is why filtering short epochs is risky.

## Code: preferred approach (filter Raw, then epoch)

```python
raw_filt = raw.copy().filter(l_freq=1.0, h_freq=40.0)
epochs = mne.Epochs(raw_filt, events, event_id=event_id,
                    tmin=-0.2, tmax=0.5, baseline=(None, 0),
                    preload=True)
```

## If you only have the epochs

You can call `epochs.filter(l_freq=1.0, h_freq=40.0)`, but the results near the edges will be less reliable. A safer option is to re-epoch with padding, filter, and then crop:

```python
# Re-epoch with padding, filter, then crop to the original window
epochs_pad = mne.Epochs(raw, events, tmin=-1.0, tmax=1.5, preload=True)
epochs_pad.filter(l_freq=1.0, h_freq=40.0)
epochs_final = epochs_pad.copy().crop(tmin=-0.2, tmax=0.5)
```

Apply baseline correction after filtering, not before.

## Follow-up options

- Do you still have the continuous Raw object, or only the saved epochs file?
- Would you like help checking filter settings (FIR vs. IIR, transition bandwidths) for your data?
- Should I look up the filtering background tutorial for details on edge effects?
